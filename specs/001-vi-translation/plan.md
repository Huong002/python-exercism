# Implementation Plan: Việt hoá `python-exercism` sang Tiếng Việt qua Orchestrator

**Branch**: `001-vi-translation` | **Date**: 2026-12-30 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification tại `specs/001-vi-translation/spec.md`

## Summary

Triển khai quy trình dịch tài liệu học thuật của repo `python-exercism` sang tiếng Việt tự nhiên bằng cách kết hợp hai skill `tech-doc-translate-vi` và `vietnamese-tech-writing`, với **Orchestrator** tự động phân chia toàn bộ phạm vi thành **Wave và Batch** (tối đa 8 file & ≤ 9.500 EN token/batch) và điều phối các fresh subagent worker chạy **`Gemini Helium (Low/Medium)`** (tự động fallback sang **`Gemini Hydrogen (Low/Medium)`**) trên gói Google AI Pro. Toàn bộ bản dịch đi qua cổng kiểm định kép cục bộ (0 quota AI) có hỗ trợ riêng cho khối admonition `~~~~exercism/*` trước khi được đánh dấu `validated` và commit checkpoint.

## Technical Context

**Language/Version**: Python 3 (scripts điều phối/validator cục bộ) + Markdown (Exercism flavored, `.markdownlint-cli2.yaml`)

**Primary Dependencies**: Stdlib Python 3 (`json`, `re`, `subprocess`, `unicodedata`, `pathlib`), `git`; tái sử dụng 2 skill tại `/home/tranhuong/.gemini/config/skills/tech-doc-translate-vi/` và `/home/tranhuong/.gemini/config/skills/vietnamese-tech-writing/` (đặc biệt `validate_copy.py`)

**Storage**: File cục bộ trong repo (`translation/glossary.json`, `translation/manifest.json`) và Git branch `001-vi-translation`

**Testing**: `translation/validate_exercism_vi.py` (kiểm định kép cấu trúc + NFC + calque + register đối chiếu `git show main:<path>`), `pre-commit` / `markdownlint-cli2` (cho file thuộc `lint_scoped`), và `git diff --name-only main -- '*.py'` (phải rỗng)

**Target Platform**: Linux (Antigravity CLI, Google AI Pro với `Gemini Helium` và `Gemini Hydrogen`)

**Project Type**: Translation pipeline & Orchestrator-dispatched documentation localization workflow

**Performance Goals**: Giữ tổng lưu lượng token cho Tier A (212 file, 34 batch) ở mức **≤ 3,2M token** (dự toán ~3,17M token); mỗi worker hoàn thành batch trong chu kỳ **≤ 3 lượt** (cộng tối đa 2 lượt sửa khi validator fail)

**Constraints**:
- Không sửa bất kỳ file `.py`, `config.json` slug/uuid, URL, code fence ```` ``` ```` hoặc inline code nào
- Bảo toàn thẻ mở/đóng `~~~~exercism/(note|caution|advanced)` nhưng dịch văn xuôi bên trong
- Giới hạn đồng thời 3–4 worker/sub-wave; tạm dừng wave khi quota cửa sổ 5 giờ ≥ 75%
- Bắt buộc Unicode NFC, bỏ dấu kiểu mới (`hoà`, `thuỷ`, `xoá`, `huỷ`), quy ước 1 câu / 1 dòng

**Scale/Scope**:
- Tổng repo: **943 file Markdown**
- **Tier A (Mặc định)**: **212 file** (34 batch, ~188.9k EN tok, ~3,17M agent tok)
- **Tier B (Mở rộng bài tập)**: **289 file** (37 batch, ~94.8k EN tok, ~2,59M agent tok)
- **Tier C (Tuỳ chọn đọc sâu)**: **188 file** (26 batch, ~169.9k EN tok, ~2,62M agent tok)
- **Tier D (Loại trừ mặc định)**: **254 file** (`reference/`, `.meta/design.md`, maintainer docs, `.github/`, `tests/`)

*Trạng thái làm rõ*: Không còn mục `NEEDS CLARIFICATION` nào. Mọi quyết định kỹ thuật đã được giải quyết trong [research.md](./research.md).

## Constitution Check

*GATE: Kiểm tra trước Phase 0 và kiểm tra lại sau thiết kế Phase 1.*

| Nguyên tắc | Pre-Design | Post-Design | Căn cứ xác minh |
|---|---|---|---|
| **I. Bất biến Cú pháp, Code & Test** | PASS | PASS | `contracts/validator-cli.md` khoá rule `EX-FENCE-001`, `EX-ADM-001`, `EX-CODE-001`, `EX-REF-001/002`, `EX-IMG-001`, `EX-ANCHOR-001` đối chiếu `git show main:<path>`; cấm sửa `.py` |
| **II. Thuật ngữ Python 3 tầng & Chống Calque** | PASS | PASS | `data-model.md` chuẩn hoá `Glossary` (`translation/glossary.json`) khoá trước khi spawn worker; `EX-CALQUE-001` + `validate_copy.py` chặn calque |
| **III. Register, Unicode NFC & Exercism MD** | PASS | PASS | Worker nhận `register` tường minh (`eng-readme` cho học viên), quy tắc NFC/kiểu mới/1 câu-1 dòng trong `contracts/orchestrator-dispatch.md` |
| **IV. Quota-Aware Orchestrator Batch Dispatch** | PASS | PASS | Batching kép (`≤ 8 file` và `≤ 9.500 EN tok`), chu kỳ 3 lượt, 3–4 worker song song, routing `Helium (Low/Medium)` + fallback `Hydrogen`, checkpoint & ngưỡng dừng 75% |
| **V. Cổng Kiểm định Tự động Kép** | PASS | PASS | `translation/validate_exercism_vi.py` (0 quota) bắt buộc exit `0` trước khi `FileRecord.status` chuyển sang `validated` |

Không có vi phạm hiến pháp nào cần ngoại lệ ở bảng Complexity Tracking.

## Project Structure

### Documentation (this feature)

```text
specs/001-vi-translation/
├── spec.md                              # Đặc tả yêu cầu & User Stories (P1–P4)
├── plan.md                              # File này (/speckit-plan output)
├── research.md                          # Phase 0: quyết định kỹ thuật & ước tính quota
├── data-model.md                        # Phase 1: schema Glossary, Manifest, Wave, Batch, ValidationReport
├── quickstart.md                        # Phase 1: hướng dẫn kiểm chứng end-to-end & đo /usage
├── contracts/
│   ├── validator-cli.md                 # Giao thức CLI & rule IDs của validate_exercism_vi.py
│   └── orchestrator-dispatch.md         # Giao thức điều phối Orchestrator ↔ Worker & prompt template
└── tasks.md                             # Phase 2 output (/speckit-tasks — chưa tạo ở bước này)
```

### Runtime Artifacts & Scripts (planned for implementation phase)

```text
translation/
├── glossary.json                        # Kho thuật ngữ Python 3 tầng + blocklist calque đã khoá
├── manifest.json                        # Bảng trạng thái 943 file, wave, batch & routing config
├── build_manifest.py                    # Đóng gói deterministic (≤ 8 file & ≤ 9.500 EN tok/batch), giữ nguyên trạng thái validated khi rerun
├── validate_exercism_vi.py              # Validator kép tương thích ~~~~exercism/* + validate_copy.py
└── orchestrate_waves.py                 # Helper truy vấn batch pending, cập nhật manifest sau sub-wave, tạo báo cáo tiến độ/resume
```

**Structure Decision**: Dịch **in-place** trực tiếp trên nhánh Git `001-vi-translation` (giữ nguyên `main` làm nguồn đối chiếu gốc), gom toàn bộ công cụ/trạng thái dịch thuật mới vào thư mục riêng `translation/` để không làm xáo trộn cấu trúc thư mục Exercism gốc và dễ dàng dọn dẹp hoặc duy trì độc lập.

## Kế hoạch Phân chia Wave / Batch & Định tuyến Model

Cách đóng gói: duyệt danh sách file đã sắp xếp theo đường dẫn trong từng wave (để giữ `about.md` / `introduction.md` / `instructions.md` cùng bài gần nhau), gom tham lam cho tới khi đạt **8 file** HOẶC vượt **9.500 EN token** (`round(len(text) / 3.8)`).

| Wave | Tier | Phạm vi nội dung | Số file | EN Tok | Số batch | Model chính | Model dự phòng | Register | Agent Tok ước tính |
|---|---|---|---:|---:|---:|---|---|---|---:|
| **`pilot`** | A | 8 file hiệu chuẩn: tách `pilot-01-medium` (`concepts/basics/about.md`, `guidos-gorgeous-lasagna/.docs/introduction.md`) và `pilot-02-low` (`concepts/basics/introduction.md`, `instructions.md`, `hints.md`, `docs/{ABOUT,INSTALLATION,LEARNING}.md`) | 8 | 12.819 | 2 | `Helium (Medium)` + `Helium (Low)` | `Hydrogen (Medium/Low)` | `eng-readme` | ~200k |
| **`wave-1-concepts-medium`** | A | 66 file `concepts/*/about.md` (trừ `basics`) | 66 | 68.747 | 10 | `Gemini Helium (Medium)` | `Gemini Hydrogen (Medium)` | `eng-readme` | ~1,03M |
| **`wave-1-concepts-low`** | A | 66 file `concepts/*/introduction.md` (trừ `basics`) | 66 | 14.439 | 9 | `Gemini Helium (Low)` | `Gemini Hydrogen (Low)` | `eng-readme` | ~565k |
| **`wave-2-concept-ex-docs`** | A | 62 file `exercises/concept/*/.docs/*` (trừ Lasagna) + 6 student `docs/*.md` + 3 `exercises/shared/.docs/*.md` + `README.md` | 72 | 92.921 | 13 | `Gemini Helium (Medium)` (batch có file `introduction.md`/`TOOLS`/`TESTS`/`TRACEBACKS`) / `Low` (còn lại) | `Gemini Hydrogen` tương ứng | `eng-readme` | ~1,37M |
| **Subtotal Tier A** | **A** | **Trọn bộ Syllabus + 21 Concept Ex + Student Docs** | **212** | **188.926** | **34** | **Helium Low/Medium** | **Hydrogen Low/Medium** | `eng-readme` | **~3,17M** |
| **`wave-3-practice`** | B | 289 file `exercises/practice/*/.docs/{instructions,instructions.append,introduction,hints}.md` | 289 | 94.768 | 37 | `Gemini Helium (Low)` | `Gemini Hydrogen (Low)` | `eng-readme` | ~2,59M |
| **Subtotal Tier A + B** | **A+B** | **Trọn bộ 172 bài tập Python** | **501** | **283.694** | **71** | **Helium Low/Medium** | **Hydrogen Low/Medium** | `eng-readme` | **~5,76M** |
| **`wave-4-approaches-articles`** | C | 154 file `.approaches/*.md` + 34 file `.articles/*.md` (tuỳ chọn) | 188 | 169.916 | 26 | `Gemini Helium (Medium)` | `Gemini Hydrogen (Medium)` | `eng-readme` | ~2,62M |
| **Total A + B + C** | **A+B+C** | **Toàn bộ tài liệu học viên** | **689** | **453.610** | **97** | **Helium Low/Medium** | **Hydrogen Low/Medium** | `eng-readme` | **~8,38M** |
| *(Excluded)* | D | `reference/**/*.md` (225), `.meta/design.md` (21), `docs/{GENERATOR,MARKDOWN,TRACK-DEVIATIONS}.md` (3), `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.github/` (2), `tests/` (1) | 254 | — | 0 (`skipped`) | — | — | `eng-impersonal` | **0** (tiết kiệm ~25%) |

## Giao thức Điều phối của Orchestrator (Execution Flow)

```mermaid
flowchart TD
    A["Load translation/manifest.json"] --> B{"Còn batch pending trong wave enabled?"}
    B -- "Không" --> Z["Chạy validator tổng & báo hoàn tất wave"]
    B -- "Có" --> C{"Quota 5h >= 75%?"}
    C -- "Có" --> P["Đánh dấu paused_quota, báo /usage & điểm resume"]
    C -- "Không" --> D["Lấy sub-wave: 3-4 batch pending"]
    D --> E["Spawn song song fresh subagent workers<br/>(Helium Low/Medium, tối đa 3 lượt/worker)"]
    E --> F{"Worker lỗi rate-limit / capacity?"}
    F -- "Có" --> G["Fallback sang Gemini Hydrogen cùng cấp"]
    F -- "Không" --> H["Thu thập JSON report từng worker"]
    G --> H
    H --> I["Orchestrator kiểm tra git diff '*.py' rỗng<br/>& cập nhật manifest.json"]
    I --> J["git commit checkpoint cho sub-wave"]
    J --> B
```

### Nhịp chạy an toàn trên Google AI Pro

- **Đợt 1 (Pilot)**: 2 batch (`pilot-01-medium`, `pilot-02-low`) → duyệt chất lượng bản dịch + chạy `/usage` ghi nhận `%` thực tế.
- **Đợt 2 (Tier A — Wave 1 & Wave 2)**: 32 batch còn lại, chạy theo ~8–11 sub-wave (3–4 worker/đợt) → dự kiến gọn trong **1–2 cửa sổ 5 giờ**.
- **Đợt 3 (Tier B — Wave 3)**: 37 batch, chạy theo ~10–12 sub-wave → rải qua **2–3 cửa sổ 5 giờ** nếu cần giữ an toàn hạn mức tuần.
- **Đợt 4 (Tier C — Wave 4, tuỳ chọn)**: 26 batch `Medium` → chạy khi người dùng bật `enabled: true` cho wave 4.

## Complexity Tracking

Không có vi phạm hiến pháp; không phát sinh độ phức tạp ngoại lệ.
