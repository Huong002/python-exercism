#!/usr/bin/env python3
"""Generate mdBook staging sources (mdbook_src/) from the Exercism Python repository.

Zero external dependencies (Python 3 standard library only).
Does NOT modify any repository source files or exercise Python files.
"""

from __future__ import annotations

import html
import json
import re
import shutil
from collections import defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = REPO_ROOT / "mdbook_src"

ADMONITION_OPEN_RE = re.compile(r"^(\s*)(~{3,})\s*exercism/([a-zA-Z0-9_-]+)\s*$")
ADMONITION_LABELS = {
    "note": "📝 Ghi chú",
    "caution": "⚠️ Lưu ý",
    "advanced": "🚀 Nâng cao",
}

STUDENT_DOCS = [
    ("ABOUT.md", "Giới thiệu Python Track"),
    ("INSTALLATION.md", "Cài đặt Python cục bộ"),
    ("LEARNING.md", "Phương pháp học"),
    ("TESTS.md", "Chạy Test bằng pytest"),
    ("TDD.md", "Thực hành TDD"),
    ("TOOLS.md", "Công cụ hỗ trợ"),
    ("PROBLEM-SOLVING.md", "Chiến lược giải bài"),
    ("TRACEBACKS.md", "Đọc Traceback"),
    ("RESOURCES.md", "Tài nguyên học thêm"),
    ("TRACK-DEVIATIONS.md", "Khác biệt của Python Track"),
]

SHARED_DOCS = [
    ("exercises/shared/.docs/tests.md", "shared-tests.md", "Hướng dẫn chạy Unit Test (chung)"),
    ("exercises/shared/.docs/help.md", "shared-help.md", "Cách tìm trợ giúp"),
]

PRACTICE_TIERS = [
    ("tier-easy", "Cơ bản (Độ khó 1–2)", range(1, 3)),
    ("tier-medium", "Trung cấp (Độ khó 3–4)", range(3, 5)),
    ("tier-hard", "Nâng cao (Độ khó 5–6)", range(5, 7)),
    ("tier-challenge", "Thử thách (Độ khó 7–9)", range(7, 10)),
]


def normalize_newlines(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def read_text(path: Path) -> str:
    return normalize_newlines(path.read_text(encoding="utf-8", errors="replace"))


def write_md(rel_path: str, content: str) -> None:
    target = OUT_DIR / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    text = normalize_newlines(content)
    if not text.endswith("\n"):
        text += "\n"
    target.write_text(text, encoding="utf-8")


def convert_exercism_markdown(text: str) -> str:
    """Convert Exercism ~~~~exercism/<kind> fenced admonitions to styled HTML divs."""
    lines = normalize_newlines(text).split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        match = ADMONITION_OPEN_RE.match(lines[i])
        if not match:
            out.append(lines[i])
            i += 1
            continue

        fence_len = len(match.group(2))
        kind = match.group(3).lower()
        close_re = re.compile(rf"^\s*~{{{fence_len},}}\s*$")
        label = ADMONITION_LABELS.get(kind, kind.replace("-", " ").title())

        i += 1
        inner_lines: list[str] = []
        while i < n and not close_re.match(lines[i]):
            inner_lines.append(lines[i])
            i += 1
        if i < n:
            i += 1  # consume closing fence

        inner = "\n".join(inner_lines).strip()
        out.append(f'<div class="exercism-callout exercism-{html.escape(kind)}">')
        out.append(f'<p class="exercism-callout-title">{html.escape(label)}</p>')
        out.append("")
        out.append(inner)
        out.append("")
        out.append("</div>")
        out.append("")

    return "\n".join(out)


def wrap_code(code: str, lang: str = "python") -> str:
    """Wrap code in a Markdown fence guaranteed not to collide with inner backticks."""
    cleaned = normalize_newlines(code).rstrip("\n")
    runs = [len(m.group(0)) for m in re.finditer(r"`+", cleaned)]
    fence = "`" * max(3, (max(runs) + 1) if runs else 3)
    return f"{fence}{lang}\n{cleaned}\n{fence}"


def spoiler(summary: str, body_md: str) -> str:
    return (
        '<details class="ex-spoiler">\n'
        f"<summary>{html.escape(summary)}</summary>\n\n"
        f"{body_md.strip()}\n\n"
        "</details>\n"
    )


def lang_for_file(path: Path) -> str:
    ext = path.suffix.lower()
    return {
        ".py": "python",
        ".json": "json",
        ".toml": "toml",
        ".yaml": "yaml",
        ".yml": "yaml",
        ".txt": "text",
        ".md": "markdown",
    }.get(ext, "")


def load_meta_config(ex_dir: Path) -> dict[str, Any]:
    meta_cfg = ex_dir / ".meta" / "config.json"
    if not meta_cfg.is_file():
        return {}
    return json.loads(meta_cfg.read_text(encoding="utf-8"))


def render_files_block(ex_dir: Path, rel_files: list[str], missing_note: str = "") -> str:
    parts: list[str] = []
    for rel in rel_files:
        fp = ex_dir / rel
        if not fp.is_file():
            continue
        code = read_text(fp)
        if len(rel_files) > 1 or "/" in rel:
            parts.append(f"**`{rel}`**\n\n{wrap_code(code, lang_for_file(fp))}")
        else:
            parts.append(wrap_code(code, lang_for_file(fp)))
    return "\n\n".join(parts) if parts else missing_note


def escape_md_label(label: str) -> str:
    return label.replace("[", r"\[").replace("]", r"\]")


def make_badge(text: str, extra_cls: str = "", href: str | None = None) -> str:
    cls = f"ex-badge {extra_cls}".strip()
    safe_text = html.escape(text)
    if href:
        return f'<a class="{cls}" href="{html.escape(href)}">{safe_text}</a>'
    return f'<span class="{cls}">{safe_text}</span>'


def render_meta_bar(
    *,
    difficulty: int | None = None,
    status: str | None = None,
    concepts: list[str] | None = None,
    concept_label: str = "Concept",
    prerequisites: list[str] | None = None,
    concept_names: dict[str, str],
    published_concepts: set[str] | None = None,
) -> str:
    badges: list[str] = []
    if difficulty is not None:
        badges.append(make_badge(f"Độ khó: {difficulty}/9", "ex-badge-diff"))
    if status:
        status_cls = "ex-badge-deprecated" if status == "deprecated" else "ex-badge-status"
        badges.append(make_badge(f"Trạng thái: {status}", status_cls))
    for slug in concepts or []:
        name = concept_names.get(slug, slug)
        has_page = slug in published_concepts if published_concepts is not None else slug in concept_names
        href = f"../concepts/{slug}.html" if has_page else None
        badges.append(make_badge(f"{concept_label}: {name}", "ex-badge-concept", href=href))
    for slug in prerequisites or []:
        name = concept_names.get(slug, slug)
        has_page = slug in published_concepts if published_concepts is not None else slug in concept_names
        href = f"../concepts/{slug}.html" if has_page else None
        badges.append(make_badge(f"Yêu cầu: {name}", href=href))
    if not badges:
        return ""
    return '<div class="ex-meta">\n' + "\n".join(badges) + "\n</div>\n"


TODO_LINE_RE = re.compile(r"^\s*#*\s*TODO\b", re.IGNORECASE)


def is_todo_stub(path: Path) -> bool:
    if not path.is_file():
        return True
    lines = [line for line in read_text(path).splitlines() if line.strip()]
    return (not lines) or all(TODO_LINE_RE.match(line) for line in lines)


def resolve_concept_body(c_dir: Path) -> Path | None:
    about_path = c_dir / "about.md"
    if not is_todo_stub(about_path):
        return about_path
    intro_path = c_dir / "introduction.md"
    if not is_todo_stub(intro_path):
        return intro_path
    return None


def strip_leading_h1(md: str) -> str:
    lines = md.lstrip("\n").split("\n")
    if lines and re.match(r"^#\s+", lines[0]):
        return "\n".join(lines[1:]).lstrip("\n")
    return md


def build() -> None:
    if OUT_DIR.exists():
        shutil.rmtree(OUT_DIR)
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    cfg = json.loads((REPO_ROOT / "config.json").read_text(encoding="utf-8"))
    concepts: list[dict[str, Any]] = cfg.get("concepts", [])
    concept_exercises: list[dict[str, Any]] = cfg.get("exercises", {}).get("concept", [])
    practice_exercises: list[dict[str, Any]] = cfg.get("exercises", {}).get("practice", [])

    concept_names: dict[str, str] = {c["slug"]: c["name"] for c in concepts}

    # Resolve concepts that have real content (skip #TODO stubs)
    published_concept_bodies: dict[str, Path] = {}
    for concept in concepts:
        slug = concept["slug"]
        c_dir = REPO_ROOT / "concepts" / slug
        if not c_dir.is_dir():
            continue
        body_src = resolve_concept_body(c_dir)
        if body_src is not None:
            published_concept_bodies[slug] = body_src
    published_concepts: set[str] = set(published_concept_bodies)

    # Partition deprecated vs active
    active_concept_ex = [e for e in concept_exercises if e.get("status") != "deprecated"]
    deprecated_concept_ex = [e for e in concept_exercises if e.get("status") == "deprecated"]
    active_practice_ex = [e for e in practice_exercises if e.get("status") != "deprecated"]
    deprecated_practice_ex = [e for e in practice_exercises if e.get("status") == "deprecated"]

    # Map concept slug -> related exercises
    concept_to_cex: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for ex in active_concept_ex:
        for slug in ex.get("concepts", []):
            concept_to_cex[slug].append(ex)

    concept_to_pex: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for ex in active_practice_ex:
        for slug in ex.get("practices", []):
            concept_to_pex[slug].append(ex)

    # Copy docs/img assets
    img_src = REPO_ROOT / "docs" / "img"
    if img_src.is_dir():
        shutil.copytree(img_src, OUT_DIR / "docs" / "img")

    # 1. Docs
    doc_entries: list[tuple[str, str]] = []
    for filename, title in STUDENT_DOCS:
        src = REPO_ROOT / "docs" / filename
        if not src.is_file():
            continue
        out_name = filename.lower()
        body = convert_exercism_markdown(read_text(src))
        write_md(f"docs/{out_name}", body)
        doc_entries.append((title, f"docs/{out_name}"))

    for rel_src, out_name, title in SHARED_DOCS:
        src = REPO_ROOT / rel_src
        if not src.is_file():
            continue
        body = convert_exercism_markdown(read_text(src))
        write_md(f"docs/{out_name}", body)
        doc_entries.append((title, f"docs/{out_name}"))

    docs_index = ["# Tài liệu hướng dẫn Exercism Python", ""]
    docs_index.append("Tập hợp các hướng dẫn cài đặt môi trường, chạy test bằng `pytest`, TDD và mẹo giải bài.")
    docs_index.append("")
    for title, rel_path in doc_entries:
        docs_index.append(f"- [{escape_md_label(title)}]({Path(rel_path).name})")
    write_md("docs/index.md", "\n".join(docs_index))

    # 2. Concept Exercises
    cex_entries: list[tuple[str, str]] = []
    for ex in active_concept_ex:
        slug = ex["slug"]
        name = ex["name"]
        ex_dir = REPO_ROOT / "exercises" / "concept" / slug
        if not ex_dir.is_dir():
            continue
        rel_out = f"concept-exercises/{slug}.md"
        write_md(
            rel_out,
            render_exercise_page(
                ex,
                ex_dir,
                is_concept=True,
                concept_names=concept_names,
                published_concepts=published_concepts,
            ),
        )
        cex_entries.append((name, rel_out))

    cex_index = [
        "# Bài tập Concept (Concept Exercises)",
        "",
        f"Tổng cộng **{len(cex_entries)}** bài tập nền tảng bám sát lộ trình Syllabus của Python track.",
        "",
        "| # | Bài tập | Concept | Yêu cầu trước | Trạng thái |",
        "|---:|---|---|---|---|",
    ]
    for idx, ex in enumerate(active_concept_ex, 1):
        slug = ex["slug"]
        if not (OUT_DIR / "concept-exercises" / f"{slug}.md").is_file():
            continue
        c_links = ", ".join(
            f"[{escape_md_label(concept_names.get(c, c))}](../concepts/{c}.md)"
            if c in published_concepts
            else escape_md_label(concept_names.get(c, c))
            for c in ex.get("concepts", [])
        ) or "—"
        p_links = ", ".join(
            f"[{escape_md_label(concept_names.get(c, c))}](../concepts/{c}.md)"
            if c in published_concepts
            else escape_md_label(concept_names.get(c, c))
            for c in ex.get("prerequisites", [])
        ) or "—"
        cex_index.append(
            f"| {idx} | [{escape_md_label(ex['name'])}]({slug}.md) | {c_links} | {p_links} | {ex.get('status', 'active')} |"
        )
    write_md("concept-exercises/index.md", "\n".join(cex_index))

    # 3. Concepts (only publish concepts with real content, skip #TODO stubs)
    concept_entries: list[tuple[str, str]] = []
    for concept in concepts:
        slug = concept["slug"]
        name = concept["name"]
        c_dir = REPO_ROOT / "concepts" / slug
        body_src = published_concept_bodies.get(slug)
        if body_src is None:
            continue

        parts = [f"# {name}", ""]
        raw_body = convert_exercism_markdown(read_text(body_src))
        parts.append(strip_leading_h1(raw_body))

        rel_cex = concept_to_cex.get(slug, [])
        rel_pex = concept_to_pex.get(slug, [])
        if rel_cex or rel_pex:
            parts.extend(["", "## Bài tập liên quan", ""])
            if rel_cex:
                parts.append("**Concept Exercises:**")
                for ex in rel_cex:
                    parts.append(f"- [{escape_md_label(ex['name'])}](../concept-exercises/{ex['slug']}.md)")
                parts.append("")
            if rel_pex:
                parts.append("**Practice Exercises:**")
                for ex in sorted(rel_pex, key=lambda x: (x.get("difficulty", 99), x["name"])):
                    diff = ex.get("difficulty", "?")
                    parts.append(
                        f"- [{escape_md_label(ex['name'])}](../practice-exercises/{ex['slug']}.md) (độ khó {diff}/9)"
                    )
                parts.append("")

        links_file = c_dir / "links.json"
        if links_file.is_file():
            try:
                links_data = json.loads(links_file.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                links_data = []
            valid_links = [
                lk
                for lk in links_data
                if isinstance(lk, dict)
                and lk.get("url")
                and lk.get("description")
                and "example.com" not in str(lk["url"]).lower()
                and not str(lk["description"]).strip().upper().startswith("TODO")
            ]
            if valid_links:
                parts.extend(["", "## Tài liệu đọc thêm", ""])
                for lk in valid_links:
                    desc = escape_md_label(str(lk["description"]).strip())
                    parts.append(f"- [{desc}]({lk['url']})")

        rel_out = f"concepts/{slug}.md"
        write_md(rel_out, "\n".join(parts))
        concept_entries.append((name, rel_out))

    concepts_index = [
        "# Lý thuyết Concept (Python Concepts)",
        "",
        f"Tổng cộng **{len(concept_entries)}** chủ đề lý thuyết Python kèm bài tập liên quan và tài liệu tham khảo.",
        "",
    ]
    for name, rel_out in concept_entries:
        concepts_index.append(f"- [{escape_md_label(name)}]({Path(rel_out).name})")
    write_md("concepts/index.md", "\n".join(concepts_index))

    # 4. Practice Exercises grouped by difficulty tier
    tier_sections: list[tuple[str, str, list[tuple[str, str]]]] = []
    sorted_practice = sorted(
        active_practice_ex,
        key=lambda e: (e.get("difficulty", 99), e["name"].lower()),
    )

    for tier_slug, tier_title, diff_range in PRACTICE_TIERS:
        tier_items = [e for e in sorted_practice if e.get("difficulty", 1) in diff_range]
        entries: list[tuple[str, str]] = []
        tier_lines = [
            f"# {tier_title}",
            "",
            f"Tổng cộng **{len(tier_items)}** bài tập thực hành.",
            "",
            "| # | Bài tập | Độ khó | Chủ đề |",
            "|---:|---|---:|---|",
        ]
        for idx, ex in enumerate(tier_items, 1):
            slug = ex["slug"]
            ex_dir = REPO_ROOT / "exercises" / "practice" / slug
            if not ex_dir.is_dir():
                continue
            rel_out = f"practice-exercises/{slug}.md"
            write_md(
                rel_out,
                render_exercise_page(
                    ex,
                    ex_dir,
                    is_concept=False,
                    concept_names=concept_names,
                    published_concepts=published_concepts,
                ),
            )
            diff = ex.get("difficulty", 1)
            entries.append((f"{ex['name']} ({diff})", rel_out))
            c_links = ", ".join(
                f"[{escape_md_label(concept_names.get(c, c))}](../concepts/{c}.md)"
                if c in published_concepts
                else escape_md_label(concept_names.get(c, c))
                for c in ex.get("practices", [])
            ) or "—"
            tier_lines.append(
                f"| {idx} | [{escape_md_label(ex['name'])}]({slug}.md) | {diff}/9 | {c_links} |"
            )

        tier_page = f"practice-exercises/{tier_slug}.md"
        write_md(tier_page, "\n".join(tier_lines))
        tier_sections.append((tier_title, tier_page, entries))

    prac_index = [
        "# Bài tập Thực hành (Practice Exercises)",
        "",
        f"Tổng cộng **{len(active_practice_ex)}** bài tập đang hoạt động, chia theo 4 mức độ khó:",
        "",
    ]
    for tier_title, tier_page, entries in tier_sections:
        prac_index.append(f"- [{escape_md_label(tier_title)}]({Path(tier_page).name}) — **{len(entries)}** bài")
    write_md("practice-exercises/index.md", "\n".join(prac_index))

    # 5. Deprecated Appendix
    dep_entries: list[tuple[str, str]] = []
    for is_concept, group in ((True, deprecated_concept_ex), (False, deprecated_practice_ex)):
        sub = "concept" if is_concept else "practice"
        prefix = "concept" if is_concept else "practice"
        for ex in sorted(group, key=lambda e: e["name"].lower()):
            slug = ex["slug"]
            ex_dir = REPO_ROOT / "exercises" / sub / slug
            if not ex_dir.is_dir():
                continue
            rel_out = f"deprecated/{prefix}-{slug}.md"
            write_md(
                rel_out,
                render_exercise_page(
                    ex,
                    ex_dir,
                    is_concept=is_concept,
                    concept_names=concept_names,
                    published_concepts=published_concepts,
                ),
            )
            tag = "Concept" if is_concept else "Practice"
            dep_entries.append((f"[{tag}] {ex['name']}", rel_out))

    dep_index = [
        "# Phụ lục: Bài tập cũ (Deprecated)",
        "",
        f"Gồm **{len(dep_entries)}** bài đã ngừng phát triển (giữ lại để tham khảo đầy đủ).",
        "",
    ]
    for label, rel_out in dep_entries:
        dep_index.append(f"- [{escape_md_label(label)}]({Path(rel_out).name})")
    write_md("deprecated/index.md", "\n".join(dep_index))

    # 6. Home page
    home = [
        "# Exercism Python — Học & Luyện Python",
        "",
        "Trang đọc trực tuyến (build bằng **mdBook**, hỗ trợ tìm kiếm toàn văn, highlight & ghi chú cá nhân đồng bộ GitHub Gist) được sinh tự động từ kho [`Huong002/python-exercism`](https://github.com/Huong002/python-exercism).",
        "",
        "## Tổng quan nội dung",
        "",
        "| Phần | Số lượng | Mô tả |",
        "|---|---:|---|",
        f"| [Bài tập Concept](concept-exercises/index.md) | **{len(cex_entries)}** | Bài tập nền tảng bám sát Syllabus |",
        f"| [Lý thuyết Concept](concepts/index.md) | **{len(concept_entries)}** | Kiến thức cốt lõi Python kèm liên kết đọc thêm |",
        f"| [Bài tập Thực hành](practice-exercises/index.md) | **{sum(len(e[2]) for e in tier_sections)}** | Chia 4 cấp độ khó từ 1 đến 9 |",
        f"| [Tài liệu hướng dẫn](docs/index.md) | **{len(doc_entries)}** | Cài đặt, `pytest`, TDD, đọc traceback |",
        f"| [Phụ lục Deprecated](deprecated/index.md) | **{len(dep_entries)}** | Các bài cũ giữ lại để tra cứu |",
        "",
        "## Cách luyện thực chiến song song trên máy",
        "",
        "```bash",
        "# Tải một bài qua Exercism CLI",
        "exercism download --track=python --exercise=guidos-gorgeous-lasagna",
        "",
        "# Chạy unit test bằng pytest (tắt cảnh báo marker của Exercism)",
        "python3 -m pytest -o markers=task",
        "```",
        "",
        "## Mẹo sử dụng trang đọc này",
        "",
        "- **Tìm kiếm nhanh:** nhấn phím `S` hoặc click biểu tượng kính lúp.",
        "- **Ẩn/hiện gợi ý & lời giải:** mỗi bài đều giấu *Gợi ý*, *Unit Test* và *Lời giải mẫu* trong thẻ thu gọn để bạn tự nghĩ trước khi mở.",
        "- **Highlight & Ghi chú:** bôi đen đoạn văn bất kỳ để tô màu, ghi chú và đồng bộ riêng lên GitHub Gist (tách biệt hoàn toàn dữ liệu với `d2l-vi`).",
    ]
    write_md("index.md", "\n".join(home))

    # 7. SUMMARY.md
    summary_lines = [
        "# Summary",
        "",
        "[Trang chủ](index.md)",
        "",
        f"- [Tài liệu hướng dẫn](docs/index.md)",
    ]
    for title, rel_path in doc_entries:
        summary_lines.append(f"  - [{escape_md_label(title)}]({rel_path})")

    summary_lines.append("")
    summary_lines.append(f"- [Bài tập Concept](concept-exercises/index.md)")
    for name, rel_path in cex_entries:
        summary_lines.append(f"  - [{escape_md_label(name)}]({rel_path})")

    summary_lines.append("")
    summary_lines.append(f"- [Lý thuyết Concept](concepts/index.md)")
    for name, rel_path in concept_entries:
        summary_lines.append(f"  - [{escape_md_label(name)}]({rel_path})")

    summary_lines.append("")
    summary_lines.append(f"- [Bài tập Thực hành](practice-exercises/index.md)")
    for tier_title, tier_page, entries in tier_sections:
        summary_lines.append(f"  - [{escape_md_label(tier_title)}]({tier_page})")
        for label, rel_path in entries:
            summary_lines.append(f"    - [{escape_md_label(label)}]({rel_path})")

    if dep_entries:
        summary_lines.append("")
        summary_lines.append(f"- [Phụ lục: Deprecated](deprecated/index.md)")
        for label, rel_path in dep_entries:
            summary_lines.append(f"  - [{escape_md_label(label)}]({rel_path})")

    write_md("SUMMARY.md", "\n".join(summary_lines))

    print(
        f"Generated mdbook_src: "
        f"{len(doc_entries)} docs, "
        f"{len(cex_entries)} concept exercises, "
        f"{len(concept_entries)} concepts, "
        f"{sum(len(e[2]) for e in tier_sections)} practice exercises, "
        f"{len(dep_entries)} deprecated."
    )


def render_exercise_page(
    ex: dict[str, Any],
    ex_dir: Path,
    *,
    is_concept: bool,
    concept_names: dict[str, str],
    published_concepts: set[str] | None = None,
) -> str:
    name = ex["name"]
    docs_dir = ex_dir / ".docs"
    meta = load_meta_config(ex_dir)
    files_meta = meta.get("files", {}) if isinstance(meta.get("files"), dict) else {}

    parts = [f"# {name}", ""]
    meta_bar = render_meta_bar(
        difficulty=None if is_concept else ex.get("difficulty"),
        status=ex.get("status"),
        concepts=ex.get("concepts", []) if is_concept else ex.get("practices", []),
        concept_label="Concept" if is_concept else "Practice",
        prerequisites=ex.get("prerequisites", []),
        concept_names=concept_names,
        published_concepts=published_concepts,
    )
    if meta_bar:
        parts.append(meta_bar)

    blurb = meta.get("blurb")
    if blurb:
        parts.append(f"> {blurb}")
        parts.append("")

    for doc_name in ("introduction.md", "instructions.md", "instructions.append.md"):
        doc_path = docs_dir / doc_name
        if doc_path.is_file():
            body = convert_exercism_markdown(read_text(doc_path)).strip()
            if body:
                parts.append(body)
                parts.append("")

    # Starter stub
    sol_files = files_meta.get("solution", [])
    if isinstance(sol_files, list) and sol_files:
        stub_md = render_files_block(ex_dir, sol_files)
        if stub_md:
            parts.extend(["## Khung code khởi đầu", "", stub_md, ""])

    # Collapsible panels
    hints_path = docs_dir / "hints.md"
    if hints_path.is_file():
        hints_md = convert_exercism_markdown(read_text(hints_path))
        parts.append(spoiler("💡 Gợi ý (Hints)", hints_md))

    test_files = files_meta.get("test", [])
    if isinstance(test_files, list) and test_files:
        test_md = render_files_block(ex_dir, test_files)
        if test_md:
            parts.append(spoiler("🧪 Unit Tests (pytest)", test_md))

    ref_key = "exemplar" if is_concept else "example"
    ref_files = files_meta.get(ref_key, [])
    if isinstance(ref_files, list) and ref_files:
        ref_md = render_files_block(ex_dir, ref_files)
        if ref_md:
            label = "✅ Lời giải mẫu (Exemplar)" if is_concept else "✅ Lời giải mẫu (Example)"
            parts.append(spoiler(label, ref_md))

    after_path = docs_dir / "after.md"
    if after_path.is_file():
        after_md = convert_exercism_markdown(read_text(after_path))
        parts.append(spoiler("📖 Đọc thêm sau bài (After)", after_md))

    return "\n".join(parts)


if __name__ == "__main__":
    build()
