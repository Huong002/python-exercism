# Nghiên cứu Kỹ thuật & Quyết định Thiết kế: Dịch `python-exercism` sang Tiếng Việt

**Branch**: `001-vi-translation` | **Date**: 2026-12-30 | **Spec**: [spec.md](./spec.md)

Tài liệu này giải quyết toàn bộ điểm kỹ thuật chưa rõ trước khi xây dựng thiết kế chi tiết ở Phase 1.

---

## 1. Xử lý khối Admonition `~~~~exercism/*` so với `validate_translation.py`

- **Vấn đề phát hiện**: Toàn repo có **107 khối admonition dấu ngã** (`82` `exercism/note`, `22` `exercism/caution`, `3` `exercism/advanced`), ví dụ trong `concepts/basics/about.md`. Script gốc `/home/tranhuong/.gemini/config/skills/tech-doc-translate-vi/scripts/validate_translation.py` coi mọi fence `~~~` là code block cần giữ nguyên 100%, nên nếu chạy nguyên bản sẽ báo lỗi sai (false positive) khi dịch văn xuôi bên trong admonition.
- **Decision**: Xây dựng script kiểm định riêng cho repo tại `translation/validate_exercism_vi.py`:
  1. Tách riêng parser cho fence `~{3,}` bắt đầu bằng `exercism/(note|caution|advanced)`: bắt buộc bảo toàn nguyên văn thẻ mở/đóng và mọi code fence ```` ``` ```` lồng bên trong, nhưng **cho phép dịch prose** và vẫn kiểm tra inline code/reference link/NFC/calque trên prose đó.
  2. Kế thừa logic kiểm tra bất biến cấu trúc (`fences`, `inline code`, `anchor IDs`, `image srcs`, `ref_defs`, `dup_ref_defs`, NFC) từ `validate_translation.py`.
  3. Gọi trực tiếp `/home/tranhuong/.gemini/config/skills/vietnamese-tech-writing/scripts/validate_copy.py` với `--register <reg>` (`eng-readme` hoặc `eng-impersonal`) và `--json` để tổng hợp báo cáo thống nhất.
  4. Đọc bản gốc trực tiếp từ `git show main:<path>` nên không cần lưu bản sao tiếng Anh thứ hai trong working tree.
- **Rationale**: Giữ đúng 0 quota AI cho kiểm định, tái sử dụng trọn vẹn hai bộ skill gốc mà không sửa đổi thư mục skill dùng chung, và loại bỏ 100% false positive trên admonition Exercism.
- **Alternatives considered**:
  - *Sửa trực tiếp `validate_translation.py` trong `~/.gemini/config/skills/`*: bị loại vì làm ảnh hưởng các dự án `mdBook`/`rust-lang/book` khác dùng chung skill.
  - *Bỏ qua admonition khi dịch*: bị loại vì admonition chứa rất nhiều hướng dẫn quan trọng cho học viên (PEP 8, quy tắc TODO, cảnh báo lỗi phổ biến).

---

## 2. Tuân thủ Quy ước Exercism Markdown & Reference Links

- **Vấn đề phát hiện**: Tài liệu `docs/MARKDOWN.md` và `.markdownlint-cli2.yaml` quy định:
  - `MD054`: bắt buộc dùng **reference links** thay vì inline link/autolink.
  - `MD048: false`: cho phép dùng song song fence dấu ngã (`~~~~exercism/*`) và backtick (```` ``` ````).
  - `MD013: false` + custom rule `max-one-sentence-per-line: true`: mỗi câu hoàn chỉnh nằm trên 1 dòng.
  - `MD004: dash`: danh sách không thứ tự dùng dấu `-`.
- **Decision**: Đưa cả 4 quy tắc trên vào prompt chuẩn của worker trong `contracts/orchestrator-dispatch.md`. Mọi shortcut reference link `[id]` khi dịch phần chữ hiển thị bắt buộc đổi thành cú pháp tường minh `[văn bản tiếng Việt][id]`, giữ nguyên mọi dòng định nghĩa `[id]: url` ở cuối file và giữ nguyên cấu trúc 1 câu / 1 dòng.
- **Rationale**: Bảo toàn khả năng render của Exercism website, ngăn đứt liên kết nội bộ/ngoài, và đảm bảo các file thuộc phạm vi `.markdownlint-cli2.yaml` tiếp tục pass CI/pre-commit.
- **Alternatives considered**:
  - *Chuyển reference link sang inline `[text](url)`*: bị loại vì vi phạm `MD054` và làm phình diff không cần thiết.

---

## 3. Kiến trúc Orchestrator & Kiểm soát Chi phí Ngữ cảnh ($O(N^2)$)

- **Vấn đề phát hiện**: Dịch tuần tự hàng trăm file trong một hội thoại kéo dài khiến toàn bộ lịch sử đọc/ghi file được gửi lại ở mỗi lượt, đội input token lên **15M–40M+**. Ngược lại, gọi 1 subagent cho mỗi file đơn lẻ lại lãng phí overhead khởi tạo (~45k token × 689 file ≈ 31M token).
- **Decision**: Áp dụng mô hình **Orchestrator phân bổ Batch động**:
  1. Đóng gói các file cùng wave thành batch theo **hai ràng buộc đồng thời**: tối đa **8 file/batch** VÀ tối đa **9.500 EN token/batch** (xác định bằng `len(text) / 3.8`).
  2. Mỗi batch giao cho **1 subagent worker mới (fresh context)** chạy đúng chu kỳ **3 lượt**:
     - Turn 1: `read_file` song song toàn bộ file trong batch + `translation/glossary.json`.
     - Turn 2: `write_file` song song ghi đè bản dịch tiếng Việt lên nhánh `001-vi-translation`.
     - Turn 3: chạy 1 lệnh `validate_exercism_vi.py --batch-id ... --json`; sửa lỗi nếu có (tối đa 2 lượt sửa), sau đó trả về **chỉ JSON tóm tắt** (không in lại nội dung file).
  3. Giới hạn song song **3–4 worker/sub-wave**; sau mỗi sub-wave Orchestrator cập nhật `translation/manifest.json`, chạy `git commit` checkpoint, và kiểm tra ngưỡng `/usage`.
  4. Cơ chế thực thi: ưu tiên dùng **`invoke_subagent`** theo từng sub-wave (3–4 worker song song) để Orchestrator dễ kiểm soát `/usage` giữa mỗi đợt; có thể bọc bằng `run_workflow` cho các wave thuần tuý đồng nhất nếu người dùng muốn chạy tự động dài hơn.
- **Rationale**: Điểm ngọt `6–8 file / ≤ 9,5k EN token` giảm tổng token của toàn bộ Tier A (212 file, 34 batch) xuống còn **~3,17M token** (tiết kiệm ~80–90% so với 1 session dài và ~65% so với 1 file/worker).
- **Alternatives considered**:
  - *Dịch 1 file/worker*: bị loại do overhead system prompt + tool schema lặp lại quá lớn.
  - *Dịch 15–20 file/worker*: bị loại do rủi ro tràn attention, tăng tỷ lệ bỏ sót file/dính calque, và context nội bộ phình lớn.

---

## 4. Phân luồng Model trên Google AI Pro (`Gemini Helium` + `Gemini Hydrogen`)

- **Bối cảnh tài khoản**: Gói **Google AI Pro** có cả **`Gemini Helium`** và **`Gemini Hydrogen`**, dùng chung bể hạn mức cuộn **5 giờ** và **hàng tuần**.
- **Decision**:
  - **`Gemini Helium (Low)`**: mặc định cho batch ngắn/vừa, cấu trúc rõ ràng (`concepts/*/introduction.md`, `exercises/practice/*/.docs/*`, `hints.md`, `docs/{ABOUT,INSTALLATION,LEARNING}.md`).
  - **`Gemini Helium (Medium)`**: dành cho batch văn xuôi lý thuyết dài hoặc bài phân tích nhiều tầng (`concepts/*/about.md`, `exercises/concept/*/.docs/introduction.md`, `docs/{TOOLS,TESTS,TDD,TRACEBACKS}.md`, `.approaches/`, `.articles/`).
  - **`Gemini Hydrogen (Low/Medium)`**: tự động fallback khi `Gemini Helium` gặp lỗi rate-limit/capacity/timeout, hoặc dùng để chạy đối chiếu chất lượng ở Pilot.
  - **Không dùng model flagship `High` thinking cho batch dịch**: dịch thuật đã có sẵn glossary + validator cục bộ 0-quota; mức `Low`/`Medium` giảm ~35–50% thinking/output token so với `High`.
- **Dự toán token theo phạm vi thực đo trên repo** (giả định `EN tok ≈ chars / 3.8`, `VI out tok ≈ 1.5 × EN tok`, agent 3-turn + 25% tool/thinking + 12% retry):

| Wave / Nhóm | Số file | EN Tok | Số batch | Agent In Tok | Agent Out Tok | Tổng Tok | Model chính |
|---|---:|---:|---:|---:|---:|---:|---|
| `pilot` (chia 2 batch hiệu chuẩn cả Low & Medium) | 8 | 12.819 | 2 | ~173k | ~27k | **~200k** | `Helium (Low)` + `Helium (Medium)` |
| `wave-1-concepts-medium` (`about.md`) | 66 | 68.747 | 10 | ~889k | ~144k | **~1,03M** | `Helium (Medium)` |
| `wave-1-concepts-low` (`introduction.md`) | 66 | 14.439 | 9 | ~534k | ~30k | **~565k** | `Helium (Low)` |
| `wave-2-concept-ex-docs` (65 concept ex + 7 docs/shared/README) | 72 | 92.921 | 13 | ~1,18M | ~195k | **~1,37M** | `Helium (Medium)` (dài) / `Low` (ngắn) |
| **Tổng Tier A (gồm Pilot)** | **212** | **188.926** | **34** | **~2,77M** | **~397k** | **~3,17M** | **1–2 cửa sổ 5h** |
| `wave-3-practice` (151 bài practice `.docs/`) | 289 | 94.768 | 37 | ~2,40M | ~199k | **~2,59M** | `Helium (Low)` |
| **Tổng Tier A + B** | **501** | **283.694** | **71** | **~5,17M** | **~596k** | **~5,76M** | **3–4 cửa sổ 5h** |
| `wave-4-approaches-articles` (Tier C tuỳ chọn) | 188 | 169.916 | 26 | ~2,26M | ~357k | **~2,62M** | `Helium (Medium)` |
| **Tổng Tier A + B + C** | **689** | **453.610** | **97** | **~7,43M** | **~953k** | **~8,38M** | **4–6 cửa sổ 5h** |

> Lưu ý: Con số `%` cửa sổ 5 giờ và `%` hạn mức tuần thực tế sẽ được hiệu chuẩn chính xác từ kết quả lệnh `/usage` ngay sau Wave `pilot`.

- **Alternatives considered**:
  - *Dùng `Gemini Neon (High)` dịch toàn bộ*: bị loại vì tốn quota gấp ~3–6× mà không cải thiện thêm độ chính xác so với `Helium` + glossary + validator.
  - *Chạy Python script gọi API trực tiếp bên ngoài*: khả thi như phương án dự phòng nếu hết quota Antigravity, nhưng không nằm trong luồng Orchestrator chính vì người dùng đã chọn chạy trên gói Google AI Pro sẵn có.

---

## 5. Phạm vi Tiering & Cô lập Git

- **Decision**: Dịch **in-place trên nhánh riêng `001-vi-translation`**, giữ nguyên `main` làm bản đối chiếu gốc (`git show main:<path>`). Loại trừ **Tier D (254 file** gồm `reference/**/*.md`, `.meta/design.md`, `docs/{GENERATOR,MARKDOWN,TRACK-DEVIATIONS}.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.github/`, `tests/`) khỏi luồng mặc định.
- **Rationale**:
  - Giữ nguyên cấu trúc đường dẫn nên 100% link tương đối và cấu trúc Exercism hoạt động bình thường.
  - Bỏ qua Tier D tiết kiệm ~25% quota (riêng `reference/track_exercises_overview.md` đã chiếm 182 KB link/badge ít giá trị đọc cho học viên).
  - Không bao giờ sửa file `.py`, giúp bộ test `pytest` của track giữ nguyên độ tin cậy 100%.
- **Alternatives considered**:
  - *Tạo thư mục song song `vi/`*: bị loại vì nhân đôi toàn bộ cấu trúc, phá vỡ liên kết tương đối sang bài tập/ảnh, và gây phức tạp cho tooling Exercism.
