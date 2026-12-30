#!/usr/bin/env python3
"""Dual-skill Exercism-aware validator for EN -> VI Markdown translations.

Combines structural invariants (handling ~~~~exercism/* admonition wrappers
whose prose is translatable while nested backtick code fences stay verbatim)
with vietnamese-tech-writing's validate_copy.py (--register, NFC, calque).

Usage:
    python3 translation/validate_exercism_vi.py --batch-id pilot-01-medium --json
    python3 translation/validate_exercism_vi.py --files concepts/basics/about.md --json
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

VIETNAMESE_TECH_WRITING_VALIDATOR = Path(
    "/home/tranhuong/.gemini/config/skills/vietnamese-tech-writing/scripts/validate_copy.py"
)

BACKTICK_FENCE_RE = re.compile(r"^ {0,3}(`{3,})(.*)$")
TILDE_OPEN_RE = re.compile(r"^ {0,3}(~{3,})(.*)$")
EXERCISM_ADM_RE = re.compile(r"^exercism/(note|caution|advanced)\s*$")
INLINE_CODE_RE = re.compile(r"(`+)([^`]*?)\1")
ANCHOR_ID_RE = re.compile(r'<(?:a|span)\b[^>]*\bid\s*=\s*"([^"]+)"[^>]*>')
IMG_SRC_HTML_RE = re.compile(r'<img\b[^>]*\bsrc\s*=\s*"([^"]+)"')
IMG_SRC_MD_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
REF_DEF_RE = re.compile(r"^ {0,3}\[([^\]]+)\]:[ \t]*(.+)$")
REF_EXPLICIT_RE = re.compile(r"\[[^\]]*\]\[([^\]]+)\]")
REF_COLLAPSED_RE = re.compile(r"\[([^\]]+)\]\[\]")
REF_SHORTCUT_RE = re.compile(r"(?<!\])\[([^\[\]]+)\](?![(\[:])")
IGNORED_REF_KEYS = {"//", "COMMENT"}

ABBREV_RE = re.compile(r"\b(?:e\.g|i\.e|etc|vs|Dr|Mr|Mrs|Ms|Prof|cf|approx)\.$", re.IGNORECASE)
SENT_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-ZÀ-Ỹ])")


@dataclass
class ParsedDoc:
    fences: list[tuple[str, str]] = field(default_factory=list)
    admonitions: list[str] = field(default_factory=list)
    admonition_marker_lines: set[int] = field(default_factory=set)
    code_fence_lines: set[int] = field(default_factory=set)
    prose_lines: list[tuple[int, str]] = field(default_factory=list)
    inline_codes: Counter[str] = field(default_factory=Counter)
    anchor_ids: list[str] = field(default_factory=list)
    image_srcs: list[str] = field(default_factory=list)
    ref_defs: dict[str, str] = field(default_factory=dict)
    dup_ref_defs: list[str] = field(default_factory=list)
    ref_uses: set[str] = field(default_factory=set)
    explicit_ref_uses: list[tuple[int, str]] = field(default_factory=list)


def strip_inline_code(line: str) -> str:
    return INLINE_CODE_RE.sub(" ", line)


PYTHON_LANGS = {"python", "py", "pycon", "python3"}
REPL_PREFIX_RE = re.compile(r"^((?:>>>|\.\.\.)\s+)(.*)$")
PRINT_DOC_RE = re.compile(r"^>>>\s+print\([^)]*\.__doc__\s*\)\s*$")


def python_docstring_skeleton(body: str) -> list[str]:
    """Normalize standalone triple-double-quoted docstrings and `print(...__doc__)` output.

    Every other line (Python code, # comments, identifiers, data strings, indentation,
    REPL prompts, and #=> markers) is kept 100% verbatim.
    """
    skeleton: list[str] = []
    in_doc = False
    in_doc_output = False

    for raw_line in body.splitlines():
        if in_doc:
            if '"""' in raw_line:
                in_doc = False
            continue

        if in_doc_output:
            stripped = raw_line.lstrip(" \t")
            if stripped.startswith("...") or stripped.startswith(">>>"):
                in_doc_output = False
            else:
                continue

        indent_len = len(raw_line) - len(raw_line.lstrip(" \t"))
        indent = raw_line[:indent_len]
        rest = raw_line[indent_len:]
        repl_prefix = ""
        rm = REPL_PREFIX_RE.match(rest)
        if rm:
            repl_prefix = rm.group(1)
            rest = rm.group(2)

        if rest.startswith('"""'):
            skeleton.append(f"{indent}{repl_prefix}<DOCSTRING>")
            if '"""' not in rest[3:]:
                in_doc = True
            continue

        if PRINT_DOC_RE.match(raw_line.strip()):
            skeleton.append(raw_line.rstrip())
            skeleton.append("<DOC_OUTPUT>")
            in_doc_output = True
            continue

        skeleton.append(raw_line.rstrip())

    return skeleton


def strip_inline_code_outside_brackets(line: str) -> str:
    """Replace inline code spans with spaces ONLY when not inside [...]."""
    out: list[str] = []
    i = 0
    n = len(line)
    depth = 0
    while i < n:
        ch = line[i]
        if ch == "`":
            j = i
            while j < n and line[j] == "`":
                j += 1
            tick_len = j - i
            end = line.find("`" * tick_len, j)
            if end != -1:
                close = end + tick_len
                if depth == 0:
                    out.append(" ")
                else:
                    out.append(line[i:close])
                i = close
                continue
        if ch == "[":
            depth += 1
        elif ch == "]" and depth > 0:
            depth -= 1
        out.append(ch)
        i += 1
    return "".join(out)


def parse_doc(text: str) -> ParsedDoc:
    doc = ParsedDoc()
    lines = text.splitlines()

    # Track nested fence state: either a verbatim code fence or an exercism admonition container
    in_code_fence = False
    code_char = ""
    code_len = 0
    code_info = ""
    code_body: list[str] = []

    adm_stack: list[int] = []  # stack of tilde lengths for open exercism/* admonitions

    for lineno, line in enumerate(lines, start=1):
        if in_code_fence:
            doc.code_fence_lines.add(lineno)
            stripped = line.lstrip()
            if (
                len(line) - len(stripped) <= 3
                and stripped.startswith(code_char * code_len)
                and stripped.strip(code_char).strip() == ""
            ):
                doc.fences.append((code_info, "\n".join(code_body)))
                in_code_fence = False
                code_char = ""
                code_len = 0
                code_info = ""
                code_body = []
            else:
                code_body.append(line)
            continue

        # Check tilde line: could close an open exercism admonition, open one, or open a verbatim tilde fence
        tm = TILDE_OPEN_RE.match(line)
        if tm:
            t_marker = tm.group(1)
            t_info = tm.group(2).strip()
            if adm_stack and t_info == "" and len(t_marker) >= adm_stack[-1]:
                adm_stack.pop()
                doc.admonition_marker_lines.add(lineno)
                continue
            am = EXERCISM_ADM_RE.match(t_info)
            if am:
                adm_stack.append(len(t_marker))
                doc.admonitions.append(t_info)
                doc.admonition_marker_lines.add(lineno)
                continue
            # Regular verbatim tilde code fence
            in_code_fence = True
            doc.code_fence_lines.add(lineno)
            code_char = "~"
            code_len = len(t_marker)
            code_info = t_info
            code_body = []
            continue

        # Check backtick code fence (works both outside and inside exercism admonitions)
        bm = BACKTICK_FENCE_RE.match(line)
        if bm:
            b_marker = bm.group(1)
            b_info = bm.group(2).strip()
            if "`" not in b_info:
                in_code_fence = True
                doc.code_fence_lines.add(lineno)
                code_char = "`"
                code_len = len(b_marker)
                code_info = b_info
                code_body = []
                continue

        # Regular prose line (including prose inside exercism admonitions)
        doc.prose_lines.append((lineno, line))

        for m in INLINE_CODE_RE.finditer(line):
            span = m.group(2)
            if span.strip():
                doc.inline_codes[span] += 1

        for m in ANCHOR_ID_RE.finditer(line):
            doc.anchor_ids.append(m.group(1))
        for m in IMG_SRC_HTML_RE.finditer(line):
            doc.image_srcs.append(m.group(1))
        for m in IMG_SRC_MD_RE.finditer(line):
            doc.image_srcs.append(m.group(1))

        rm = REF_DEF_RE.match(line)
        if rm:
            key = rm.group(1).strip().upper()
            val = rm.group(2).strip()
            if key in doc.ref_defs:
                doc.dup_ref_defs.append(rm.group(1))
            doc.ref_defs[key] = val

    if in_code_fence:
        doc.fences.append((code_info, "\n".join(code_body)))

    # Extract reference link usages from non-code, non-definition prose lines
    for lineno, line in doc.prose_lines:
        if REF_DEF_RE.match(line):
            continue
        cleaned = strip_inline_code_outside_brackets(line)
        # Strip inline markdown links [text](url) so inner text isn't misread as shortcut ref
        cleaned_no_inline = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", " ", cleaned)
        for m in REF_EXPLICIT_RE.finditer(cleaned_no_inline):
            key = m.group(1).strip().upper()
            doc.ref_uses.add(key)
            doc.explicit_ref_uses.append((lineno, m.group(1)))
        for m in REF_COLLAPSED_RE.finditer(cleaned_no_inline):
            key = m.group(1).strip().upper()
            doc.ref_uses.add(key)
        # Remove explicit and collapsed refs before scanning shortcut refs
        remainder = REF_EXPLICIT_RE.sub(" ", cleaned_no_inline)
        remainder = REF_COLLAPSED_RE.sub(" ", remainder)
        for m in REF_SHORTCUT_RE.finditer(remainder):
            key = m.group(1).strip().upper()
            if key in doc.ref_defs:
                doc.ref_uses.add(key)

    return doc


def check_multi_sentence(line: str) -> bool:
    s = line.strip()
    if not s:
        return False
    if s.startswith(("#", "|", ">", "<", "-", "*", "+", "```", "~~~", "[comment]:")):
        return False
    if re.match(r"^\d+\.\s", s):
        return False
    if REF_DEF_RE.match(line):
        return False
    cleaned = strip_inline_code(s)
    # Strip URLs and markdown link destinations
    cleaned = re.sub(r"https?://\S+", "", cleaned)
    cleaned = re.sub(r"\([^)]*\)", "", cleaned)
    parts = SENT_SPLIT_RE.split(cleaned)
    if len(parts) <= 1:
        return False
    for prev in parts[:-1]:
        token = prev.strip().split()[-1] if prev.strip() else ""
        if ABBREV_RE.search(token):
            return False
    return True


def git_show(source_ref: str, rel_path: str) -> str:
    proc = subprocess.run(
        ["git", "show", f"{source_ref}:{rel_path}"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    if proc.returncode != 0:
        raise RuntimeError(f"git show {source_ref}:{rel_path} failed: {proc.stderr.strip()}")
    return proc.stdout


def run_validate_copy(
    target_text: str,
    admonition_marker_lines: set[int],
    register: str,
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    if not VIETNAMESE_TECH_WRITING_VALIDATOR.exists():
        raise RuntimeError(f"Missing validator: {VIETNAMESE_TECH_WRITING_VALIDATOR}")

    # Blank out ~~~~exercism/* open/close marker lines and verbatim code fence lines
    # (preserving 1-based line numbers) so validate_copy.py lints prose inside admonitions
    # without flagging intentional raw code or inline-code examples.
    lines = target_text.splitlines(keepends=True)
    patched = []
    for lineno, line in enumerate(lines, start=1):
        if lineno in admonition_marker_lines:
            patched.append("\n" if line.endswith("\n") else "")
        else:
            patched.append(strip_inline_code(line))

    tmp_path: str | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".md", encoding="utf-8", delete=False
        ) as tmp:
            tmp.write("".join(patched))
            tmp_path = tmp.name

        proc = subprocess.run(
            [
                sys.executable,
                str(VIETNAMESE_TECH_WRITING_VALIDATOR),
                tmp_path,
                "--register",
                register,
                "--json",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if proc.returncode not in (0, 1):
            raise RuntimeError(f"validate_copy.py failed ({proc.returncode}): {proc.stderr.strip()}")
        data = json.loads(proc.stdout)
    finally:
        if tmp_path and os.path.exists(tmp_path):
            os.unlink(tmp_path)

    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    for f in data.get("findings", []):
        entry = {
            "rule": f"VTW-{f.get('rule', 'UNKNOWN')}",
            "line": int(f.get("line", 0)),
            "message": f.get("message", ""),
        }
        if f.get("severity") == "error":
            errors.append(entry)
        else:
            warnings.append(entry)
    return errors, warnings


def validate_one(
    rel_path: str,
    source_ref: str,
    calques: list[dict[str, Any]],
    register: str,
    lint_scoped: bool,
    fix_nfc: bool,
    strict: bool,
) -> dict[str, Any]:
    target_path = Path(rel_path)
    if not target_path.exists():
        raise RuntimeError(f"Target file not found: {rel_path}")

    src_text = git_show(source_ref, rel_path)
    tgt_text = target_path.read_text(encoding="utf-8")

    if fix_nfc:
        norm = unicodedata.normalize("NFC", tgt_text)
        if norm != tgt_text:
            target_path.write_text(norm, encoding="utf-8")
            tgt_text = norm

    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []

    src = parse_doc(src_text)
    tgt = parse_doc(tgt_text)

    # EX-NFC-001 (prose lines only; verbatim code fences & inline code must stay byte-identical to source)
    for lineno, line in tgt.prose_lines:
        prose_only = strip_inline_code(line)
        if unicodedata.normalize("NFC", prose_only) != prose_only:
            errors.append(
                {
                    "rule": "EX-NFC-001",
                    "line": lineno,
                    "message": "Non-NFC (decomposed NFD) Unicode detected.",
                }
            )
            break

    # EX-FENCE-001
    if len(src.fences) != len(tgt.fences):
        errors.append(
            {
                "rule": "EX-FENCE-001",
                "line": 0,
                "message": f"Code fence count mismatch: source={len(src.fences)}, target={len(tgt.fences)}.",
            }
        )
    else:
        for idx, ((si, sb), (ti, tb)) in enumerate(zip(src.fences, tgt.fences), start=1):
            if si != ti:
                errors.append(
                    {
                        "rule": "EX-FENCE-001",
                        "line": 0,
                        "message": f"Fence #{idx} info string changed: '{si}' -> '{ti}'.",
                    }
                )
            if sb != tb:
                lang = si.split()[0].lower() if si.strip() else ""
                if lang in PYTHON_LANGS:
                    src_skel = python_docstring_skeleton(sb)
                    tgt_skel = python_docstring_skeleton(tb)
                    if src_skel != tgt_skel:
                        diff_msg = ""
                        for li in range(max(len(src_skel), len(tgt_skel))):
                            s_l = src_skel[li] if li < len(src_skel) else "<EOF>"
                            t_l = tgt_skel[li] if li < len(tgt_skel) else "<EOF>"
                            if s_l != t_l:
                                diff_msg = f" First diff: '{s_l}' -> '{t_l}'."
                                break
                        errors.append(
                            {
                                "rule": "EX-FENCE-001",
                                "line": 0,
                                "message": f"Fence #{idx} ({si}) non-docstring content differs from source.{diff_msg}",
                            }
                        )
                else:
                    errors.append(
                        {
                            "rule": "EX-FENCE-001",
                            "line": 0,
                            "message": f"Fence #{idx} ({si or 'plain'}) body differs from source.",
                        }
                    )

    # EX-ADM-001
    if src.admonitions != tgt.admonitions:
        errors.append(
            {
                "rule": "EX-ADM-001",
                "line": 0,
                "message": f"Exercism admonition wrappers mismatch: source={src.admonitions}, target={tgt.admonitions}.",
            }
        )

    # EX-CODE-001
    missing_code = src.inline_codes - tgt.inline_codes
    if missing_code:
        sample = ", ".join(f"`{k}` (x{v})" for k, v in list(missing_code.items())[:8])
        errors.append(
            {
                "rule": "EX-CODE-001",
                "line": 0,
                "message": f"Missing or modified inline code span(s): {sample}.",
            }
        )

    # EX-IMG-001
    if src.image_srcs != tgt.image_srcs:
        errors.append(
            {
                "rule": "EX-IMG-001",
                "line": 0,
                "message": f"Image src mismatch: source={src.image_srcs}, target={tgt.image_srcs}.",
            }
        )

    # EX-ANCHOR-001
    tgt_anchors = set(tgt.anchor_ids)
    missing_anchors = [aid for aid in src.anchor_ids if aid not in tgt_anchors]
    if missing_anchors:
        errors.append(
            {
                "rule": "EX-ANCHOR-001",
                "line": 0,
                "message": f"Missing anchor ID(s) from source: {missing_anchors}.",
            }
        )

    # EX-REF-001
    src_dup_keys = {d.upper() for d in src.dup_ref_defs}
    new_dup_defs = [d for d in tgt.dup_ref_defs if d.upper() not in src_dup_keys]
    if new_dup_defs:
        errors.append(
            {
                "rule": "EX-REF-001",
                "line": 0,
                "message": f"Duplicate reference definitions: {new_dup_defs}.",
            }
        )
    ref_defs_missing = 0
    for key, url in src.ref_defs.items():
        if key not in tgt.ref_defs:
            ref_defs_missing += 1
            errors.append(
                {
                    "rule": "EX-REF-001",
                    "line": 0,
                    "message": f"Missing reference definition '[{key.lower()}]: {url}'.",
                }
            )
        elif tgt.ref_defs[key] != url:
            errors.append(
                {
                    "rule": "EX-REF-001",
                    "line": 0,
                    "message": f"Reference URL changed for '[{key.lower()}]': '{url}' -> '{tgt.ref_defs[key]}'.",
                }
            )

    # EX-REF-002
    src_missing_explicit = {
        raw_key.strip().upper()
        for _, raw_key in src.explicit_ref_uses
        if raw_key.strip().upper() not in src.ref_defs
    }
    for lineno, raw_key in tgt.explicit_ref_uses:
        norm_key = raw_key.strip().upper()
        if norm_key not in tgt.ref_defs and norm_key not in src_missing_explicit:
            errors.append(
                {
                    "rule": "EX-REF-002",
                    "line": lineno,
                    "message": f"Explicit reference '[{raw_key}]' has no matching definition.",
                }
            )
    for key in sorted(src.ref_uses):
        if key in IGNORED_REF_KEYS or key not in src.ref_defs:
            continue
        if key not in tgt.ref_uses:
            errors.append(
                {
                    "rule": "EX-REF-002",
                    "line": 0,
                    "message": f"Reference [{key.lower()}] is defined and used in source but unreferenced in target; use [văn bản][{key.lower()}].",
                }
            )

    # EX-CALQUE-001
    for lineno, line in tgt.prose_lines:
        cleaned = strip_inline_code(line).lower()
        for item in calques:
            bad = item.get("calque", "")
            if not bad:
                continue
            pat = r"(?<!\w)" + re.escape(bad.lower()) + r"(?!\w)"
            if re.search(pat, cleaned):
                entry = {
                    "rule": "EX-CALQUE-001",
                    "line": lineno,
                    "message": f"Calque '{bad}' for '{item.get('en', '')}'; prefer '{item.get('prefer', '')}'.",
                }
                if item.get("severity", "warn") == "error":
                    errors.append(entry)
                else:
                    warnings.append(entry)

    # EX-SENT-001
    for lineno, line in tgt.prose_lines:
        if check_multi_sentence(line):
            entry = {
                "rule": "EX-SENT-001",
                "line": lineno,
                "message": "Multiple sentences on one prose line (Exercism max-one-sentence-per-line).",
            }
            if lint_scoped:
                errors.append(entry)
            else:
                warnings.append(entry)

    # VTW-* (vietnamese-tech-writing)
    vtw_err, vtw_warn = run_validate_copy(
        tgt_text, tgt.admonition_marker_lines | tgt.code_fence_lines, register
    )
    errors.extend(vtw_err)
    warnings.extend(vtw_warn)

    exit_code = 1 if (errors or (strict and warnings)) else 0
    return {
        "path": rel_path,
        "exit_code": exit_code,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "fences_src": len(src.fences),
            "fences_vi": len(tgt.fences),
            "admonitions_src": len(src.admonitions),
            "admonitions_vi": len(tgt.admonitions),
            "ref_defs_missing": ref_defs_missing,
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate translated Exercism Python Track Markdown files against main."
    )
    parser.add_argument("--files", nargs="*", default=[], help="Relative Markdown file paths.")
    parser.add_argument("--batch-id", default=None, help="Batch ID from translation/manifest.json.")
    parser.add_argument("--manifest", default="translation/manifest.json", help="Manifest path.")
    parser.add_argument("--source-ref", default="main", help="Git ref holding EN source.")
    parser.add_argument("--glossary", default="translation/glossary.json", help="Glossary JSON path.")
    parser.add_argument("--register", default=None, choices=["eng-readme", "eng-impersonal"])
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON ValidationReport.")
    parser.add_argument("--fix-nfc", action="store_true", help="Normalize target files to NFC in place.")
    parser.add_argument("--strict", action="store_true", help="Treat warnings as errors.")
    args = parser.parse_args()

    try:
        glossary = json.loads(Path(args.glossary).read_text(encoding="utf-8"))
        calques = glossary.get("banned_calques", [])
    except Exception as exc:
        print(f"ERROR: Failed to load glossary '{args.glossary}': {exc}", file=sys.stderr)
        return 2

    file_meta: dict[str, dict[str, Any]] = {}
    targets: list[str] = []
    manifest_path = Path(args.manifest)
    if manifest_path.exists():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            for rec in manifest.get("files", []):
                file_meta[rec["path"]] = rec
            if args.batch_id:
                matched = [b for b in manifest.get("batches", []) if b["batch_id"] == args.batch_id]
                if not matched:
                    print(f"ERROR: Batch '{args.batch_id}' not found in {args.manifest}.", file=sys.stderr)
                    return 2
                targets.extend(matched[0]["file_paths"])
        except Exception as exc:
            print(f"ERROR: Failed to parse manifest '{args.manifest}': {exc}", file=sys.stderr)
            return 2
    elif args.batch_id:
        print(f"ERROR: Manifest '{args.manifest}' not found (required for --batch-id).", file=sys.stderr)
        return 2

    targets.extend(args.files)
    # Deduplicate preserving order
    seen: set[str] = set()
    unique_targets = []
    for t in targets:
        norm = t.replace(os.sep, "/").lstrip("./")
        if norm not in seen:
            seen.add(norm)
            unique_targets.append(norm)

    if not unique_targets:
        print("ERROR: Specify --batch-id or --files.", file=sys.stderr)
        return 2

    results: list[dict[str, Any]] = []
    passed = 0
    failed = 0

    try:
        for rel_path in unique_targets:
            meta = file_meta.get(rel_path, {})
            reg = args.register or meta.get("register") or "eng-readme"
            lint_scoped = bool(meta.get("lint_scoped", False))
            res = validate_one(
                rel_path=rel_path,
                source_ref=args.source_ref,
                calques=calques,
                register=reg,
                lint_scoped=lint_scoped,
                fix_nfc=args.fix_nfc,
                strict=args.strict,
            )
            results.append(res)
            if res["exit_code"] == 0:
                passed += 1
            else:
                failed += 1
    except Exception as exc:
        print(f"ERROR: Infrastructure failure: {exc}", file=sys.stderr)
        return 2

    report = {
        "batch_id": args.batch_id,
        "source_ref": args.source_ref,
        "checked_files": len(results),
        "passed_files": passed,
        "failed_files": failed,
        "results": results,
    }

    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for r in results:
            status = "OK" if r["exit_code"] == 0 else "FAIL"
            print(f"[{status}] {r['path']} (errors={len(r['errors'])}, warnings={len(r['warnings'])})")
            for e in r["errors"]:
                print(f"  ERROR {e['rule']} L{e['line']}: {e['message']}")
            for w in r["warnings"]:
                print(f"  WARN  {w['rule']} L{w['line']}: {w['message']}")
        print(f"Summary: {passed}/{len(results)} passed, {failed} failed.")

    return 1 if failed > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
