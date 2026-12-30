# Feature Specification: Kế hoạch Dịch thuật `python-exercism` sang Tiếng Việt

**Feature Branch**: `001-vi-translation`

**Created**: 2026-12-30

**Status**: Ready for Planning

**Input**: Kết hợp 2 skill `tech-doc-translate-vi` và `vietnamese-tech-writing` để lên kế hoạch dịch `python-exercism` sang tiếng Việt, tối ưu quota trên Google AI Pro với `Gemini Helium` và `Gemini Hydrogen`, đồng thời phân chia wave/batch và thiết kế Orchestrator điều phối dịch tự động.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Khởi tạo Hạ tầng Dịch thuật, Validator Kép và Chạy Pilot (Priority: P1)

Hệ thống cần xây dựng sẵn bộ khung dùng chung (`translation/glossary.json`, `translation/manifest.json`, `translation/validate_exercism_vi.py`) và thực hiện **1 batch Pilot (8 file đại diện)** thông qua Orchestrator gọi worker **`Gemini Helium (Low)`** để kiểm chứng chất lượng bản dịch kết hợp 2 skill, kiểm thử validator xử lý được khối `~~~~exercism/*`, và đo chính xác `%` tiêu hao quota thực tế bằng `/usage` trước khi chạy diện rộng.

**Why this priority**: Ngăn ngừa sai lệch thuật ngữ, lỗi validator giả (false positive trên admonition `~~~~exercism/*`), và lãng phí quota nếu prompt/batch size chưa tối ưu.

**Independent Test**: Chạy `translation/validate_exercism_vi.py` trên 8 file Pilot sau khi dịch xong (đối chiếu với bản gốc tại `main`), xác nhận exit code `0`, 0 lỗi NFC/calque/code-fence/link, 0 file `.py` bị chỉnh sửa, và người dùng duyệt giọng văn kèm số đo `/usage`.

**Acceptance Scenarios**:

1. **Given** nhánh `001-vi-translation` chứa bản gốc tiếng Anh từ `main` và `translation/glossary.json` đã khoá, **When** Orchestrator điều phối batch `pilot-01` (8 file: `concepts/basics/{about,introduction}.md`, `exercises/concept/guidos-gorgeous-lasagna/.docs/{introduction,instructions,hints}.md`, `docs/{ABOUT,INSTALLATION,LEARNING}.md`) tới worker `Gemini Helium (Low)`, **Then** cả 8 file được dịch tự nhiên theo register `eng-readme` và vượt qua validator kép với exit code `0`.
2. **Given** file có chứa khối admonition `~~~~exercism/note` hoặc `~~~~exercism/caution`, **When** chạy `translation/validate_exercism_vi.py`, **Then** validator chấp nhận phần văn xuôi bên trong được dịch sang tiếng Việt nhưng báo lỗi nếu thẻ mở/đóng `~~~~exercism/*` hoặc code block ```` ``` ```` bên trong bị sửa đổi.
3. **Given** lệnh `/usage` được chạy trước và sau batch `pilot-01`, **When** ghi nhận mức tiêu hao `Δ5h%` và `Δweekly%`, **Then** có thể ngoại suy trực tiếp tổng quota cho Tier A (27 batch), Tier A+B (63 batch), và Tier A+B+C (87 batch).

---

### User Story 2 - Dịch Tier A: Lộ trình Cốt lõi Syllabus (212 file, ~27 batch) (Priority: P2)

Sau khi Pilot đạt chuẩn, Orchestrator phân bổ và điều phối dịch toàn bộ **Tier A** gồm **212 file** (95.605 từ, ~180k EN token):
- **Wave 1 (`concepts/*`)**: 134 file (`about.md` và `introduction.md` của 67 concept), chia thành **~17 batch**.
- **Wave 2 (`exercises/concept/*/.docs/*` + student `docs/` + `exercises/shared/` + `README.md`)**: 78 file (65 file concept exercise + 13 file hướng dẫn học viên), chia thành **~10 batch**.

**Why this priority**: Hoàn thành trọn bộ tài liệu Syllabus và 21 bài concept exercises giúp học viên Việt Nam học toàn bộ kiến thức nền tảng Python của track.

**Independent Test**: Kiểm tra toàn bộ 212 file Tier A có trạng thái `validated` trong `translation/manifest.json`, chạy validator hàng loạt đạt exit code `0`, `git diff --stat main -- '*.py'` rỗng, và các link tham chiếu nội bộ không gãy.

**Acceptance Scenarios**:

1. **Given** `translation/manifest.json` đánh dấu 212 file Tier A ở trạng thái `pending`, **When** Orchestrator điều phối Wave 1 rồi Wave 2 theo từng sub-wave (3–4 worker song song), **Then** mỗi worker hoàn thành batch của mình trong tối đa 3 lượt, ghi kết quả vào `manifest.json`, và Orchestrator tạo `git commit` checkpoint sau mỗi sub-wave.
2. **Given** một batch lý thuyết dài (`concepts/*/about.md` hoặc `exercises/concept/*/.docs/introduction.md`), **When** Orchestrator phân bổ worker, **Then** batch đó được định tuyến tới `Gemini Helium (Medium)` thay vì `Low`.

---

### User Story 3 - Dịch Tier B: 151 Bài luyện tập Practice (289 file, ~36 batch) (Priority: P3)

Orchestrator tiếp tục điều phối **Wave 3** để dịch toàn bộ **289 file** trong `exercises/practice/*/.docs/{instructions,instructions.append,introduction,hints}.md` (56.325 từ, ~90k EN token), chia thành **~36 batch** rải qua 3–4 cửa sổ quota 5 giờ.

**Why this priority**: Kết hợp Tier A + B hoàn tất toàn bộ 172 bài tập thực hành của Python Track trên Exercism.

**Independent Test**: Toàn bộ 289 file Tier B đạt `validated` trong `manifest.json`, 0 lỗi validator kép, 0 file `.py` bị đụng tới, và không làm mất định dạng bài toán/ví dụ input-output.

**Acceptance Scenarios**:

1. **Given** Wave 1–2 đã hoàn tất và hạn mức quota còn đủ ngưỡng an toàn, **When** Orchestrator thả sub-wave của Wave 3 bằng `Gemini Helium (Low)`, **Then** các batch ngắn được dịch nhanh, validate sạch, và checkpoint sau mỗi sub-wave.
2. **Given** một worker `Gemini Helium` gặp lỗi quá tải hoặc chạm giới hạn tốc độ tạm thời, **When** Orchestrator xử lý lỗi, **Then** hệ thống tự động fallback sang `Gemini Hydrogen (Low/Medium)` cùng batch đó mà không làm mất trạng thái các file đã hoàn thành.

---

### User Story 4 - Dịch Tier C (Tuỳ chọn): Approaches & Articles (188 file, ~24 batch) (Priority: P4)

Khi người dùng muốn mở rộng đọc sâu lời giải sau khi hoàn tất Tier A+B, Orchestrator điều phối **Wave 4** cho **188 file** (`154` file trong `.approaches/*.md` + `34` file trong `.articles/*.md`, 79.516 từ, ~161k EN token), chia thành **~24 batch** định tuyến ưu tiên tới **`Gemini Helium (Medium)`**.

**Why this priority**: Nội dung phân tích nâng cao/đọc mở rộng, chỉ cần thiết sau khi cốt lõi và đề bài đã sẵn sàng.

**Independent Test**: Toàn bộ 188 file Tier C đạt `validated` trong `manifest.json`, mọi code snippet phân tích thuật toán được giữ nguyên 100%.

**Acceptance Scenarios**:

1. **Given** người dùng kích hoạt phạm vi mở rộng Tier C, **When** Orchestrator chạy Wave 4, **Then** toàn bộ batch được phân bổ tới `Gemini Helium (Medium)` (fallback `Gemini Hydrogen (Medium)`) và vượt qua cổng validator kép.

---

### Edge Cases

- **File quá lớn vượt ngân sách 1 batch** (ví dụ `concepts/sets/about.md` 17 KB, `docs/TOOLS.md` 25 KB, `exercises/practice/wordy/.approaches/introduction.md` 25 KB): Orchestrator phải gom theo ngân sách token (**~8–10k EN token/batch**) thay vì cố định số file, nên file lớn có thể đi thành batch 2–4 file.
- **Khối admonition Exercism có dấu ngã lồng nhau hoặc code block bên trong** (`~~~~exercism/note` chứa ```` ```python ```` và reference links nội bộ): Parser của validator chỉ coi marker `~~~~exercism/...` là vỏ wrapper cần bảo toàn, còn văn xuôi bên trong được kiểm tra NFC/calque và code block ```` ``` ```` bên trong giữ nguyên tuyệt đối.
- **Shortcut reference links (`[duck typing]`) và link definitions ở cuối file**: Khi dịch text hiển thị, phải chuyển sang `[duck typing][duck typing]` hoặc `[văn bản tiếng Việt][duck typing]` để giữ liên kết hoạt động.
- **File nằm trong `.markdownlint-cli2.yaml`**: Khi dịch các file thuộc scope lint, cần giữ quy tắc `max-one-sentence-per-line` và style danh sách `-`.
- **Quota cửa sổ 5 giờ chạm ngưỡng cảnh báo (> 75%) giữa một Wave**: Orchestrator dừng cấp batch mới, hoàn tất/commit các batch đang chạy, cập nhật `manifest.json`, và báo trạng thái tạm dừng kèm điểm tiếp tục (resume) chính xác.
- **Không phạm vi (Out of Scope / Non-Goals)**: Tier D (**254 file** tài liệu nội bộ/maintainer/reference như `reference/**/*.md`, `.meta/design.md`, `docs/{GENERATOR,MARKDOWN,TRACK-DEVIATIONS}.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `.github/`, `tests/`) KHÔNG nằm trong luồng dịch mặc định nhằm tiết kiệm ~25% quota; toàn bộ file `.py`, `slug`/`uuid` trong `config.json`, và URL trong `links.json` không bao giờ được dịch.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Hệ thống PHẢI tạo và khoá `translation/glossary.json` theo chính sách 3 tầng của `tech-doc-translate-vi` và blocklist calque của `vietnamese-tech-writing` trước khi chạy bất kỳ worker dịch nào.
- **FR-002**: Hệ thống PHẢI tạo `translation/manifest.json` quản lý đầy đủ danh sách file thuộc các Tier (A, B, C, và ghi nhận rõ Tier D là `skipped`), chia theo `wave_id` và `batch_id` dựa trên cả giới hạn số file (tối đa 8 file/batch) lẫn ngân sách token (~8–10k EN token/batch).
- **FR-003**: Hệ thống PHẢI cung cấp script kiểm định cục bộ `translation/validate_exercism_vi.py` đối chiếu trực tiếp file dịch với bản gốc trên `git show main:<path>`, hỗ trợ `~~~~exercism/*`, kiểm tra code fence/inline code/reference link/anchor/image/Unicode NFC/calque, và gọi `validate_copy.py --register <reg>`.
- **FR-004**: Orchestrator PHẢI điều phối batch qua các fresh subagent worker mới với ngân sách tối đa 3 lượt/worker, song song tối đa 3–4 worker, và KHÔNG in lại toàn văn file dịch trong phản hồi của worker.
- **FR-005**: Orchestrator PHẢI định tuyến model theo độ phức tạp batch: `Gemini Helium (Low)` cho batch ngắn/vừa, `Gemini Helium (Medium)` cho batch lý thuyết dài/`.approaches/`, và tự động fallback sang `Gemini Hydrogen (Low/Medium)` khi Helium lỗi hoặc quá tải.
- **FR-006**: Mỗi worker chỉ được phép thực hiện tối đa 2 lượt sửa lỗi khi validator báo fail; nếu vẫn fail phải đánh dấu `failed` để Orchestrator ghi nhận và xử lý lại thay vì lặp vô hạn.
- **FR-007**: Orchestrator PHẢI thực hiện `git commit` checkpoint sau mỗi sub-wave và cung cấp điểm resume chính xác từ `translation/manifest.json` khi tạm dừng do quota.
- **FR-008**: Toàn bộ quá trình dịch diễn ra trên nhánh riêng `001-vi-translation`, bảo toàn cấu trúc thư mục gốc để mọi liên kết tương đối tiếp tục hoạt động.
- **FR-009**: Hệ thống KHÔNG được chỉnh sửa bất kỳ file `.py`, `config.json` key/slug/uuid, hoặc URL nào.
- **FR-010**: Script xây dựng manifest (`translation/build_manifest.py`) PHẢI đảm bảo phân chia ổn định (deterministic) và có thể chạy lại mà không ghi đè trạng thái của các file đã `validated`.

### Key Entities

- **`Glossary`**: Kho thuật ngữ 3 tầng (`tier1_keep_english`, `tier2_gloss_first`, `tier3_guidance`, `banned_calques`) cùng cấu hình `tone_style` (`moi`) và `unicode_form` (`NFC`).
- **`TranslationManifest`**: Bảng điều khiển trạng thái toàn repo gồm metadata phiên bản, cấu hình routing/concurrency, danh sách `Wave`, `Batch`, và `FileRecord`.
- **`Wave`**: Nhóm logic theo thứ tự ưu tiên học thuật (`pilot`, `wave-1-concepts`, `wave-2-concept-ex-docs`, `wave-3-practice`, `wave-4-approaches-articles`).
- **`Batch`**: Đơn vị công việc gửi cho 1 subagent worker (tối đa 8 file, ~8–10k EN token), mang `model_tier`, `register`, `assigned_model`, `status`, và danh sách file.
- **`FileRecord`**: Trạng thái từng file Markdown (`path`, `tier`, `wave_id`, `batch_id`, `register`, `en_chars`, `est_en_tokens`, `status`, `validator_exit`, `attempts`, `model_used`).
- **`ValidationReport`**: Kết quả đầu ra JSON của `translation/validate_exercism_vi.py` liệt kê lỗi/cảnh báo cấu trúc, NFC, calque và register theo từng file.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% file trong phạm vi kích hoạt (Pilot = 8, Tier A = 212, tuỳ chọn Tier B = 289, Tier C = 188) đạt trạng thái `validated` với exit code `0` từ `translation/validate_exercism_vi.py`.
- **SC-002**: 0% file `.py`, `slug`/`uuid` trong `config.json`, hoặc nội dung bên trong code block ```` ``` ```` bị thay đổi so với nhánh `main`.
- **SC-003**: 0 lỗi Unicode NFD và 0 calque mức `error` xuất hiện trong toàn bộ bản dịch.
- **SC-004**: Tổng lưu lượng token tiêu thụ của Agent cho Tier A giữ ở mức **≤ 3,2M token** (giảm ~80–90% so với dịch nối tiếp 1 session).
- **SC-005**: Quy trình Pilot cung cấp số đo thực tế `%` cửa sổ 5 giờ và `%` tuần qua `/usage` để dự báo sai số thấp cho các Wave còn lại.
- **SC-006**: Khi bị gián đoạn giữa chừng (do hết quota 5 giờ hoặc lỗi mạng), 100% batch đã commit được giữ nguyên và Orchestrator tiếp tục đúng từ batch `pending` kế tiếp mà không dịch trùng file.

## Assumptions

- Tài khoản sử dụng là **Google AI Pro** có quyền gọi cả **`Gemini Helium`** (`Low`/`Medium`) và **`Gemini Hydrogen`** (`Low`/`Medium`), với hai hạn mức cuộn 5 giờ và hàng tuần dùng chung bể Gemini.
- Hai skill `tech-doc-translate-vi` và `vietnamese-tech-writing` đã được cài đặt sẵn tại `/home/tranhuong/.gemini/config/skills/`.
- Môi trường có sẵn Python 3, `git`, và có thể gọi `pre-commit` / `markdownlint-cli2` cho các file thuộc `.markdownlint-cli2.yaml`.
- Dịch in-place trên nhánh `001-vi-translation` được ưu tiên hơn thư mục song song vì giữ nguyên liên kết tương đối và lịch sử diff rõ ràng với `main`.
