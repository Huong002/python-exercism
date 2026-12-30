#!/usr/bin/env python3
"""Deterministic manifest builder for python-exercism EN -> VI translation.

Scans all Markdown files, assigns Tier/Wave/Register, packs homogeneous batches
bounded by both max_files_per_batch (8) and max_en_tokens_per_batch (9500),
and preserves progress of existing validated/in_progress records on rerun.
"""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

MAX_FILES_PER_BATCH = 8
MAX_EN_TOKENS_PER_BATCH = 9500
CHARS_PER_TOKEN = 3.8

EXCLUDE_DIRS = {".git", ".specify", "specs", "translation", "__pycache__", ".pytest_cache"}

PILOT_MEDIUM_FILES = {
    "concepts/basics/about.md",
    "exercises/concept/guidos-gorgeous-lasagna/.docs/introduction.md",
}

PILOT_LOW_FILES = {
    "concepts/basics/introduction.md",
    "exercises/concept/guidos-gorgeous-lasagna/.docs/instructions.md",
    "exercises/concept/guidos-gorgeous-lasagna/.docs/hints.md",
    "docs/ABOUT.md",
    "docs/INSTALLATION.md",
    "docs/LEARNING.md",
}

MAINTAINER_DOCS = {
    "docs/GENERATOR.md",
    "docs/MARKDOWN.md",
    "docs/TRACK-DEVIATIONS.md",
}

WAVE2_MEDIUM_DOCS = {
    "docs/TOOLS.md",
    "docs/TESTS.md",
    "docs/TDD.md",
    "docs/TRACEBACKS.md",
}

LINT_SCOPED_FILES = {
    "docs/GENERATOR.md",
    "docs/MARKDOWN.md",
    "docs/TRACK-DEVIATIONS.md",
    "tests/README.md",
}

DEFAULT_ROUTING: dict[str, Any] = {
    "max_parallel_workers": 4,
    "max_files_per_batch": MAX_FILES_PER_BATCH,
    "max_en_tokens_per_batch": MAX_EN_TOKENS_PER_BATCH,
    "max_worker_fix_attempts": 2,
    "quota_pause_threshold_pct": 75,
    "models": {
        "low": "Gemini Helium (Low)",
        "medium": "Gemini Helium (Medium)",
        "fallback_low": "Gemini Hydrogen (Low)",
        "fallback_medium": "Gemini Hydrogen (Medium)",
    },
}

WAVE_DEFS = [
    ("pilot", "A", True),
    ("wave-2-concept-ex-docs", "A", True),
    ("wave-1-concepts-low", "A", True),
    ("wave-1-concepts-medium", "A", True),
    ("wave-3-practice", "B", False),
    ("wave-4-approaches-articles", "C", False),
]

BATCH_PREFIX = {
    "wave-2-concept-ex-docs": "w2",
    "wave-1-concepts-low": "w1l",
    "wave-1-concepts-medium": "w1m",
    "wave-3-practice": "w3",
    "wave-4-approaches-articles": "w4",
}


def classify_file(rel_path: str, est_tok: int) -> tuple[str, str | None, str, str]:
    """Return (tier, wave_id, register, model_tier)."""
    if rel_path in PILOT_MEDIUM_FILES:
        return ("A", "pilot", "eng-readme", "medium")
    if rel_path in PILOT_LOW_FILES:
        return ("A", "pilot", "eng-readme", "low")

    parts = rel_path.split("/")

    if parts[0] == "concepts":
        if parts[-1] == "about.md":
            return ("A", "wave-1-concepts-medium", "eng-readme", "medium")
        return ("A", "wave-1-concepts-low", "eng-readme", "low")

    if parts[0] == "exercises" and len(parts) > 1 and parts[1] == "concept" and ".docs" in parts:
        model_tier = "medium" if (parts[-1] == "introduction.md" or est_tok >= 2500) else "low"
        return ("A", "wave-2-concept-ex-docs", "eng-readme", model_tier)

    if (
        rel_path in MAINTAINER_DOCS
        or rel_path in ("CONTRIBUTING.md", "CODE_OF_CONDUCT.md")
        or parts[0] in (".github", "tests", "reference")
        or (parts[0] == "exercises" and ".meta" in parts)
    ):
        return ("D", None, "eng-impersonal", "low")

    if (
        parts[0] == "docs"
        or (parts[0] == "exercises" and len(parts) > 1 and parts[1] == "shared")
        or rel_path == "README.md"
    ):
        model_tier = "medium" if (rel_path in WAVE2_MEDIUM_DOCS or est_tok >= 2500) else "low"
        return ("A", "wave-2-concept-ex-docs", "eng-readme", model_tier)

    if (
        parts[0] == "exercises"
        and len(parts) > 1
        and parts[1] == "practice"
        and (".approaches" in parts or ".articles" in parts)
    ):
        return ("C", "wave-4-approaches-articles", "eng-readme", "medium")

    if parts[0] == "exercises" and len(parts) > 1 and parts[1] == "practice" and ".docs" in parts:
        return ("B", "wave-3-practice", "eng-readme", "low")

    return ("D", None, "eng-impersonal", "low")


def pack_homogeneous(
    items: list[tuple[str, int, str]],
    max_files: int = MAX_FILES_PER_BATCH,
    max_tok: int = MAX_EN_TOKENS_PER_BATCH,
) -> list[tuple[str, list[str], int]]:
    """Greedy deterministic packing keeping files of same path prefix together."""
    batches: list[tuple[str, list[str], int]] = []
    cur_paths: list[str] = []
    cur_tok = 0
    cur_tier: str | None = None

    for path, tok, tier in sorted(items, key=lambda x: (x[2], x[0])):
        if cur_paths and (
            tier != cur_tier or len(cur_paths) >= max_files or cur_tok + tok > max_tok
        ):
            assert cur_tier is not None
            batches.append((cur_tier, cur_paths, cur_tok))
            cur_paths = []
            cur_tok = 0
        cur_tier = tier
        cur_paths.append(path)
        cur_tok += tok

    if cur_paths and cur_tier is not None:
        batches.append((cur_tier, cur_paths, cur_tok))
    return batches


def compute_wave_status(wave_batches: list[dict[str, Any]]) -> str:
    if not wave_batches:
        return "pending"
    statuses = {b["status"] for b in wave_batches}
    if statuses == {"validated"}:
        return "completed"
    if statuses == {"pending"}:
        return "pending"
    return "in_progress"


def build_manifest(root: Path, output_path: Path) -> dict[str, Any]:
    existing_files: dict[str, dict[str, Any]] = {}
    existing_batches: dict[str, dict[str, Any]] = {}
    existing_waves: dict[str, dict[str, Any]] = {}
    routing = json.loads(json.dumps(DEFAULT_ROUTING))

    if output_path.exists():
        old = json.loads(output_path.read_text(encoding="utf-8"))
        existing_files = {r["path"]: r for r in old.get("files", [])}
        existing_batches = {b["batch_id"]: b for b in old.get("batches", [])}
        existing_waves = {w["wave_id"]: w for w in old.get("waves", [])}
        if isinstance(old.get("routing"), dict):
            routing = old["routing"]

    max_files = int(routing["max_files_per_batch"])
    max_tok = int(routing["max_en_tokens_per_batch"])
    models = routing["models"]

    file_records: list[dict[str, Any]] = []
    wave_items: dict[str, list[tuple[str, int, str]]] = {w[0]: [] for w in WAVE_DEFS}

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in EXCLUDE_DIRS)
        for fn in sorted(filenames):
            if not fn.endswith(".md"):
                continue
            abs_path = Path(dirpath) / fn
            rel_path = abs_path.relative_to(root).as_posix()
            text = abs_path.read_text(encoding="utf-8", errors="replace")
            en_chars = len(text)
            est_tok = max(1, round(en_chars / CHARS_PER_TOKEN))

            tier, wave_id, register, model_tier = classify_file(rel_path, est_tok)
            prev = existing_files.get(rel_path)

            if prev and prev.get("status") in ("validated", "in_progress", "translated", "failed"):
                status = prev["status"]
                validator_exit = prev.get("validator_exit")
                attempts = prev.get("attempts", 0)
                model_used = prev.get("model_used")
                updated_at = prev.get("updated_at")
            else:
                status = "skipped" if tier == "D" else "pending"
                validator_exit = None
                attempts = 0
                model_used = None
                updated_at = None

            rec = {
                "path": rel_path,
                "tier": tier,
                "wave_id": wave_id,
                "batch_id": None,
                "register": register,
                "en_chars": en_chars,
                "est_en_tokens": est_tok,
                "lint_scoped": rel_path in LINT_SCOPED_FILES,
                "status": status,
                "validator_exit": validator_exit,
                "attempts": attempts,
                "model_used": model_used,
                "updated_at": updated_at,
            }
            file_records.append(rec)
            if wave_id is not None:
                wave_items[wave_id].append((rel_path, est_tok, model_tier))

    file_by_path = {r["path"]: r for r in file_records}
    batches: list[dict[str, Any]] = []
    waves: list[dict[str, Any]] = []

    for wave_id, tier, default_enabled in WAVE_DEFS:
        wave_batch_ids: list[str] = []
        wave_batch_objs: list[dict[str, Any]] = []

        if wave_id == "pilot":
            packed: list[tuple[str, str, list[str], int]] = []
            med_paths = sorted(PILOT_MEDIUM_FILES)
            med_tok = sum(file_by_path[p]["est_en_tokens"] for p in med_paths)
            packed.append(("pilot-01-medium", "medium", med_paths, med_tok))

            low_paths = sorted(PILOT_LOW_FILES)
            low_tok = sum(file_by_path[p]["est_en_tokens"] for p in low_paths)
            packed.append(("pilot-02-low", "low", low_paths, low_tok))
        else:
            raw = pack_homogeneous(wave_items[wave_id], max_files=max_files, max_tok=max_tok)
            prefix = BATCH_PREFIX[wave_id]
            packed = [
                (f"{prefix}-{idx:03d}", m_tier, paths, tok)
                for idx, (m_tier, paths, tok) in enumerate(raw, start=1)
            ]

        for batch_id, m_tier, paths, est_tok in packed:
            for p in paths:
                file_by_path[p]["batch_id"] = batch_id
            prev_b = existing_batches.get(batch_id)
            if prev_b and prev_b.get("file_paths") == paths:
                b_status = prev_b.get("status", "pending")
                fallback_used = bool(prev_b.get("fallback_used", False))
                assigned_model = prev_b.get("assigned_model", models[m_tier])
                worker_cid = prev_b.get("worker_conversation_id")
                err_sum = prev_b.get("error_summary")
            else:
                b_status = "pending"
                fallback_used = False
                assigned_model = models[m_tier]
                worker_cid = None
                err_sum = None

            b_obj = {
                "batch_id": batch_id,
                "wave_id": wave_id,
                "model_tier": m_tier,
                "assigned_model": assigned_model,
                "fallback_used": fallback_used,
                "register": "eng-readme",
                "file_paths": paths,
                "est_en_tokens": est_tok,
                "status": b_status,
                "worker_conversation_id": worker_cid,
                "error_summary": err_sum,
            }
            batches.append(b_obj)
            wave_batch_ids.append(batch_id)
            wave_batch_objs.append(b_obj)

        prev_w = existing_waves.get(wave_id)
        enabled = bool(prev_w.get("enabled", default_enabled)) if prev_w else default_enabled
        checkpoints = list(prev_w.get("checkpoint_commits", [])) if prev_w else []
        w_status = prev_w.get("status") if (prev_w and prev_w.get("status") == "paused_quota") else compute_wave_status(wave_batch_objs)

        waves.append(
            {
                "wave_id": wave_id,
                "tier": tier,
                "enabled": enabled,
                "status": w_status,
                "batch_ids": wave_batch_ids,
                "checkpoint_commits": checkpoints,
            }
        )

    file_records.sort(key=lambda r: r["path"])

    return {
        "schema_version": "1.0.0",
        "source_ref": "main",
        "target_branch": "001-vi-translation",
        "generated_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "routing": routing,
        "waves": waves,
        "batches": batches,
        "files": file_records,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build deterministic translation/manifest.json.")
    parser.add_argument("--root", default=".", help="Repository root path.")
    parser.add_argument("--output", default="translation/manifest.json", help="Output manifest path.")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    manifest = build_manifest(root, out)
    out.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    tier_counts: dict[str, int] = {}
    for f in manifest["files"]:
        tier_counts[f["tier"]] = tier_counts.get(f["tier"], 0) + 1
    print(
        f"Wrote {out}: files={len(manifest['files'])} "
        f"(A={tier_counts.get('A', 0)}, B={tier_counts.get('B', 0)}, "
        f"C={tier_counts.get('C', 0)}, D={tier_counts.get('D', 0)}), "
        f"waves={len(manifest['waves'])}, batches={len(manifest['batches'])}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
