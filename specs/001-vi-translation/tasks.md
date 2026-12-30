---

description: "Danh sách tác vụ triển khai dịch python-exercism sang tiếng Việt qua Orchestrator"
---

# Tasks: Việt hoá `python-exercism` sang Tiếng Việt qua Orchestrator

**Input**: Tài liệu thiết kế từ `/specs/001-vi-translation/`

**Prerequisites**: [plan.md](./plan.md), [spec.md](./spec.md), [research.md](./research.md), [data-model.md](./data-model.md), [contracts/validator-cli.md](./contracts/validator-cli.md), [contracts/orchestrator-dispatch.md](./contracts/orchestrator-dispatch.md), [quickstart.md](./quickstart.md), [constitution.md](../../.specify/memory/constitution.md)

**Tests**: Không sinh unit test TDD vì đặc tả không yêu cầu; dự án sử dụng cổng kiểm định kép cục bộ (0 quota AI) `translation/validate_exercism_vi.py` và kiểm tra `git diff --name-only main -- '*.py'` ở từng phase.

**Organization**: Các tác vụ được nhóm theo User Story (`US1`–`US4`) theo thứ tự ưu tiên ROI thực tế (`pilot` → `wave-2-concept-ex-docs` → `wave-1-concepts-low` → `wave-1-concepts-medium` → `wave-3-practice` → `wave-4-approaches-articles`).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Có thể chạy song song (khác file, không phụ thuộc tác vụ chưa xong)
- **[Story]**: Nhãn User Story (`[US1]`, `[US2]`, `[US3]`, `[US4]`) — chỉ dùng trong Phase 3–6
- Mọi tác vụ đều ghi rõ đường dẫn file tương đối từ gốc repo

## Path Conventions

- Hạ tầng dịch thuật & kiểm định mới: `translation/`
- Tài liệu Spec-Kit: `specs/001-vi-translation/`
- Bản dịch Markdown: in-place trên nhánh `001-vi-translation`, đối chiếu bản gốc từ `main`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Xác nhận nhánh Git, cấu trúc thư mục `translation/` và sự sẵn sàng của hai bộ skill cục bộ

- [X] T001 Xác nhận đang ở nhánh `001-vi-translation` với baseline `main` sạch và tạo thư mục làm việc `translation/`
- [X] T002 [P] Kiểm tra đường dẫn hai script kiểm định gốc (`/home/tranhuong/.gemini/config/skills/tech-doc-translate-vi/scripts/validate_translation.py` và `/home/tranhuong/.gemini/config/skills/vietnamese-tech-writing/scripts/validate_copy.py`) và ghi lại hằng số đường dẫn cùng hướng dẫn vận hành tại `translation/README.md`
- [X] T003 [P] Kiểm tra `.gitignore` và xác nhận các artifact trong `translation/` (`glossary.json`, `manifest.json`, `*.py`, `*.md`) được Git theo dõi sạch trên nhánh `001-vi-translation`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Xây dựng bộ thuật ngữ khoá, validator kép tương thích `~~~~exercism/*`, manifest deterministic và helper điều phối Orchestrator trước khi chạy bất kỳ worker dịch nào

**⚠️ CRITICAL**: Không bắt đầu bất kỳ User Story nào cho tới khi Phase 2 hoàn tất và `T009` đạt exit code `0`

- [X] T004 [P] Tạo bộ thuật ngữ Python 3 tầng và danh sách calque cấm đã khoá tại `translation/glossary.json` theo các trường ràng buộc trong `specs/001-vi-translation/data-model.md`: `Glossary.version`, `Glossary.tone_style`, `Glossary.unicode_form`, `Glossary.default_register`, `Glossary.tier1_keep_english`, `Glossary.tier2_gloss_first`, `Glossary.tier3_guidance`, `Glossary.banned_calques` (đồng bộ từ `tech-doc-translate-vi/references/terminology-policy.md` và `vietnamese-tech-writing/references/glossary.md`)
- [X] T005 [P] Triển khai script kiểm định kép tương thích Exercism tại `translation/validate_exercism_vi.py` theo hợp đồng `specs/001-vi-translation/contracts/validator-cli.md` (xử lý wrapper `~~~~exercism/(note|caution|advanced)`, đối chiếu `git show main:<path>`, gọi `validate_copy.py --register <reg> --json`, kiểm tra rule `EX-FENCE-001`, `EX-ADM-001`, `EX-CODE-001`, `EX-REF-001`, `EX-REF-002`, `EX-IMG-001`, `EX-ANCHOR-001`, `EX-NFC-001`, `EX-CALQUE-001`, `EX-SENT-001`) và xuất JSON theo schema trong `specs/001-vi-translation/data-model.md`: `ValidationReport.batch_id`, `ValidationReport.source_ref`, `ValidationReport.checked_files`, `ValidationReport.passed_files`, `ValidationReport.failed_files`, `ValidationReport.results`
- [X] T006 Triển khai script đóng gói manifest deterministic tại `translation/build_manifest.py` giữ nguyên trạng thái các bản ghi đã `validated` khi chạy lại, và tuân thủ đầy đủ schema/ràng buộc trong `specs/001-vi-translation/data-model.md`: `TranslationManifest.schema_version`, `TranslationManifest.source_ref`, `TranslationManifest.target_branch`, `TranslationManifest.generated_at`, `TranslationManifest.routing`, `TranslationManifest.waves`, `TranslationManifest.batches`, `TranslationManifest.files`, `RoutingConfig.max_parallel_workers`, `RoutingConfig.max_files_per_batch`, `RoutingConfig.max_en_tokens_per_batch`, `RoutingConfig.max_worker_fix_attempts`, `RoutingConfig.quota_pause_threshold_pct`, `RoutingConfig.models.low`, `RoutingConfig.models.medium`, `RoutingConfig.models.fallback_low`, `RoutingConfig.models.fallback_medium`, `Wave.wave_id`, `Wave.tier`, `Wave.enabled`, `Wave.status`, `Wave.batch_ids`, `Wave.checkpoint_commits`, `Batch.batch_id`, `Batch.wave_id`, `Batch.model_tier`, `Batch.assigned_model`, `Batch.fallback_used`, `Batch.register`, `Batch.file_paths`, `Batch.est_en_tokens`, `Batch.status`, `Batch.worker_conversation_id`, `Batch.error_summary`, `FileRecord.path`, `FileRecord.tier`, `FileRecord.wave_id`, `FileRecord.batch_id`, `FileRecord.register`, `FileRecord.en_chars`, `FileRecord.est_en_tokens`, `FileRecord.lint_scoped`, `FileRecord.status`, `FileRecord.validator_exit`, `FileRecord.attempts`, `FileRecord.model_used`, `FileRecord.updated_at`
- [X] T007 Chạy `translation/build_manifest.py` để sinh `translation/manifest.json` và xác nhận đúng số lượng toàn repo (`943` file: Tier A `212` file / `34` batch, Tier B `289` file / `37` batch, Tier C `188` file / `26` batch, Tier D `254` file đặt `FileRecord.status = skipped` theo `specs/001-vi-translation/data-model.md`), mặc định bật `Wave.enabled = true` cho `pilot` và Tier A
- [X] T008 Triển khai helper điều phối Orchestrator tại `translation/orchestrate_waves.py` theo hợp đồng `specs/001-vi-translation/contracts/orchestrator-dispatch.md` để chọn sub-wave gồm 3–4 batch `pending`, sinh payload prompt cho worker, cập nhật `Batch.status`, `Batch.worker_conversation_id`, `Batch.fallback_used`, `Batch.error_summary`, `FileRecord.status`, `FileRecord.validator_exit`, `FileRecord.attempts`, `FileRecord.model_used`, `FileRecord.updated_at` và `Wave.checkpoint_commits` (tham chiếu `specs/001-vi-translation/data-model.md`), đồng thời hỗ trợ fallback `Gemini Helium` → `Gemini Hydrogen` và trạng thái `paused_quota`
- [X] T009 Chạy dry-run 0-quota bằng `translation/validate_exercism_vi.py --batch-id pilot-01-medium --json` và `--batch-id pilot-02-low --json` đối chiếu `main` để xác nhận exit code `0`, `admonitions_src == admonitions_vi`, và không phát sinh false positive trên `~~~~exercism/*`

**Checkpoint**: Hạ tầng `translation/` sẵn sàng — có thể bắt đầu triển khai Pilot (MVP)

---

## Phase 3: User Story 1 - Khởi tạo & Hiệu chuẩn Pilot + Đo `/usage` (Priority: P1) 🎯 MVP

**Goal**: Dịch thử 8 file đại diện qua Orchestrator với cả hai mức `Gemini Helium (Medium)` và `Gemini Helium (Low)`, xác minh chất lượng bản dịch kết hợp 2 skill, và đo chính xác `%` tiêu hao quota thực tế bằng `/usage`

**Independent Test**: Cả 2 batch `pilot-01-medium` và `pilot-02-low` đạt exit code `0` từ `translation/validate_exercism_vi.py`, `git diff --name-only main -- '*.py'` rỗng, và có báo cáo ngoại suy quota tại `translation/pilot-quota-report.md`

- [X] T010 [US1] Ghi nhận mức `/usage` nền (`5h_before`, `weekly_before`) và điều phối batch `pilot-01-medium` (`concepts/basics/about.md`, `exercises/concept/guidos-gorgeous-lasagna/.docs/introduction.md`) tới worker `Gemini Helium (Medium)` theo đúng chu kỳ 3 lượt trong `specs/001-vi-translation/contracts/orchestrator-dispatch.md`
- [X] T011 [P] [US1] Điều phối song song batch `pilot-02-low` (`concepts/basics/introduction.md`, `exercises/concept/guidos-gorgeous-lasagna/.docs/instructions.md`, `exercises/concept/guidos-gorgeous-lasagna/.docs/hints.md`, `docs/ABOUT.md`, `docs/INSTALLATION.md`, `docs/LEARNING.md`) tới worker `Gemini Helium (Low)` theo `specs/001-vi-translation/contracts/orchestrator-dispatch.md`
- [X] T012 [US1] Chạy `translation/validate_exercism_vi.py` trên cả `pilot-01-medium` và `pilot-02-low`, cập nhật kết quả qua `translation/orchestrate_waves.py` vào `translation/manifest.json` (tám file đạt `validated`, wave `pilot` đạt `completed`)
- [X] T013 [US1] Xác nhận `git diff --name-only main -- '*.py'` rỗng, ghi nhận `/usage` sau Pilot (`Δ5h%`, `Δweekly%`), lập bảng ngoại suy quota cho Tier A / A+B / A+B+C tại `translation/pilot-quota-report.md`, và tạo `git commit` checkpoint cho `pilot`
- [X] T014 [US1] Rà soát chất lượng giọng văn và thuật ngữ trên 8 file Pilot cùng người dùng; khoá mọi điều chỉnh cần thiết trong `translation/glossary.json` trước khi thả các wave lớn

**Checkpoint**: MVP Pilot hoàn tất và đã hiệu chuẩn được `%` quota thực tế cho Google AI Pro

---

## Phase 4: User Story 2 - Dịch Tier A: Lộ trình Cốt lõi Syllabus (Priority: P2)

**Goal**: Hoàn tất toàn bộ **204 file còn lại (32 batch)** của Tier A theo thứ tự ưu tiên ROI cao nhất: `wave-2-concept-ex-docs` (dùng học & code ngay) → `wave-1-concepts-low` (tra cứu nhanh) → `wave-1-concepts-medium` (lý thuyết sâu)

**Independent Test**: Toàn bộ **212 file Tier A** (gồm Pilot) đạt `validated` trong `translation/manifest.json`, chạy validator hàng loạt exit code `0`, và `git diff --name-only main -- '*.py'` rỗng

- [X] T015 [US2] Điều phối `wave-2-concept-ex-docs` (**72 file, 13 batch**: `exercises/concept/*/.docs/*.md` trừ Lasagna, 6 file student `docs/*.md`, 3 file `exercises/shared/.docs/*.md`, `README.md`) theo từng sub-wave 3–4 worker song song (`Gemini Helium (Medium)` cho batch dài, `Low` cho batch ngắn; fallback `Gemini Hydrogen`), cập nhật `translation/manifest.json` và commit checkpoint sau mỗi sub-wave
- [X] T016 [US2] Chạy `translation/validate_exercism_vi.py` kiểm định toàn bộ 72 file `wave-2-concept-ex-docs` và cập nhật `Wave.status = completed` trong `translation/manifest.json`
- [X] T017 [US2] Điều phối `wave-1-concepts-low` (**66 file `concepts/*/introduction.md`, 9 batch**) theo từng sub-wave 3–4 worker `Gemini Helium (Low)` (fallback `Gemini Hydrogen (Low)`), cập nhật `translation/manifest.json` và commit checkpoint sau mỗi sub-wave
- [X] T018 [US2] Điều phối `wave-1-concepts-medium` (**66 file `concepts/*/about.md`, 10 batch**) theo từng sub-wave 3–4 worker `Gemini Helium (Medium)` (fallback `Gemini Hydrogen (Medium)`), tự động tạm dừng (`paused_quota`) nếu `/usage` cửa sổ 5 giờ đạt ngưỡng `75%` trong `translation/manifest.json`, và commit checkpoint sau mỗi sub-wave
- [ ] T019 [US2] Thử lại các batch Tier A có trạng thái `failed` (nếu có) thông qua `translation/orchestrate_waves.py` với fallback `Gemini Hydrogen (Medium)` cho tới khi cả 212 file Tier A đạt `validated` trong `translation/manifest.json`
- [ ] T020 [US2] Chạy tổng kiểm tra Tier A (`translation/validate_exercism_vi.py` trên đủ 212 file + xác nhận `git diff --name-only main -- '*.py'` rỗng) và tạo `git commit` cột mốc hoàn tất Tier A

**Checkpoint**: Trọn bộ Syllabus 67 concepts + 21 concept exercises + tài liệu học viên đã Việt hoá sạch (Tier A hoàn tất)

---

## Phase 5: User Story 3 - Dịch Tier B: 151 Bài luyện tập Practice (Priority: P3)

**Goal**: Mở rộng dịch toàn bộ **289 file (37 batch)** trong `exercises/practice/*/.docs/{instructions,instructions.append,introduction,hints}.md` để hoàn tất trọn bộ 172 bài tập Python trên Exercism

**Independent Test**: Toàn bộ **289 file Tier B** đạt `validated` trong `translation/manifest.json`, 0 lỗi validator kép, 0 file `.py` bị chỉnh sửa

- [ ] T021 [US3] Bật `wave-3-practice` (`Wave.enabled = true`) trong `translation/manifest.json` và tuỳ chọn ưu tiên lát cắt bài tập đầu tiên (`w3-001`..`w3-012`) theo nhịp quota thực đo từ `translation/pilot-quota-report.md`
- [ ] T022 [US3] Điều phối `wave-3-practice` Phần 1 (~18 batch đầu của `exercises/practice/*/.docs/*.md`) theo từng sub-wave 3–4 worker `Gemini Helium (Low)` (fallback `Gemini Hydrogen (Low)`), kiểm tra `/usage` giữa các sub-wave và commit checkpoint vào nhánh `001-vi-translation`
- [ ] T023 [US3] Điều phối `wave-3-practice` Phần 2 (~19 batch còn lại của `exercises/practice/*/.docs/*.md`) bằng worker `Gemini Helium (Low)` (fallback `Gemini Hydrogen (Low)`), cập nhật `translation/manifest.json` và commit checkpoint sau mỗi sub-wave
- [ ] T024 [US3] Xử lý retry các batch Tier B `failed` (nếu có) bằng `Gemini Hydrogen (Low/Medium)` và chạy `translation/validate_exercism_vi.py` trên đủ 289 file Tier B
- [ ] T025 [US3] Xác nhận toàn vẹn Tier A+B (501 file `validated` trong `translation/manifest.json`, 0 file `.py` thay đổi so với `main`) và tạo `git commit` cột mốc hoàn tất Tier B

**Checkpoint**: Hoàn tất trọn bộ 172 bài tập Python (Tier A + B = 501 file)

---

## Phase 6: User Story 4 - Dịch Tier C (Tuỳ chọn): Approaches & Articles (Priority: P4)

**Goal**: Khi còn dư địa hạn mức tuần và có nhu cầu đọc sâu lời giải, dịch **188 file (26 batch)** trong `exercises/practice/*/.{approaches,articles}/*.md` bằng `Gemini Helium (Medium)`

**Independent Test**: Toàn bộ **188 file Tier C** đạt `validated` trong `translation/manifest.json`, mọi code snippet phân tích thuật toán giữ nguyên 100%

- [ ] T026 [US4] Xác nhận dư địa hạn mức tuần bằng `/usage`, sau đó bật `wave-4-approaches-articles` (`Wave.enabled = true`) trong `translation/manifest.json`
- [ ] T027 [US4] Điều phối `wave-4-approaches-articles` Phần 1 (~13 batch đầu của `exercises/practice/*/.{approaches,articles}/*.md`) theo sub-wave tối đa 3 worker `Gemini Helium (Medium)` (fallback `Gemini Hydrogen (Medium)`), cập nhật `translation/manifest.json` và commit checkpoint sau mỗi sub-wave
- [ ] T028 [US4] Điều phối `wave-4-approaches-articles` Phần 2 (~13 batch còn lại của `exercises/practice/*/.{approaches,articles}/*.md`) bằng `Gemini Helium (Medium)`, retry các batch lỗi bằng `Gemini Hydrogen (Medium)`, và commit checkpoint sau mỗi sub-wave
- [ ] T029 [US4] Chạy `translation/validate_exercism_vi.py` kiểm định đủ 188 file Tier C và tạo `git commit` cột mốc hoàn tất Tier C

**Checkpoint**: Hoàn tất toàn bộ tài liệu học viên (Tier A + B + C = 689 file)

---

## Phase 7: Polish & Cross-Cutting Verification

**Purpose**: Kiểm chứng tổng thể trên toàn bộ phạm vi đã kích hoạt, đảm bảo không có hồi quy lint hoặc thay đổi ngoài ý muốn

- [ ] T030 [P] Chạy bộ kiểm chứng end-to-end theo `specs/001-vi-translation/quickstart.md` trên toàn bộ file `validated` trong `translation/manifest.json`
- [ ] T031 [P] Chạy kiểm tra `pre-commit` / `markdownlint-cli2` cho mọi file đã dịch có `FileRecord.lint_scoped = true` trong `.markdownlint-cli2.yaml` để xác nhận 0 lỗi hồi quy format
- [ ] T032 Chạy `git diff --name-only main -- '*.py' config.json` xác nhận 0 file `.py` và 0 slug/UUID `config.json` bị sửa; xác nhận toàn bộ 254 file Tier D trong `translation/manifest.json` vẫn giữ trạng thái `skipped`
- [ ] T033 Lập báo cáo tổng kết tiến độ dịch, thống kê model sử dụng (`Helium` vs fallback `Hydrogen`), và tổng quota thực tế tại `translation/final-report.md` trước khi bàn giao nhánh `001-vi-translation`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1 (Setup)**: Bắt đầu ngay, không có phụ thuộc.
- **Phase 2 (Foundational)**: Phụ thuộc Phase 1 — **CHẶN toàn bộ User Stories** cho tới khi `T009` pass.
- **Phase 3 (US1 — Pilot)**: Phụ thuộc Phase 2; hoàn tất hiệu chuẩn `/usage` và duyệt `translation/glossary.json` trước khi mở rộng.
- **Phase 4 (US2 — Tier A)**: Phụ thuộc US1 (`T014`), thực thi theo thứ tự ROI cao nhất: `T015–T016` (`wave-2`) → `T017` (`wave-1-low`) → `T018` (`wave-1-medium`) → `T019–T020`.
- **Phase 5 (US3 — Tier B)**: Khuyến nghị chạy sau US2 để giữ gọn hạn mức tuần, nhưng độc lập về mặt kỹ thuật sau khi US1 khoá glossary.
- **Phase 6 (US4 — Tier C)**: Tuỳ chọn sau US3 khi còn dư địa quota tuần.
- **Phase 7 (Polish)**: Chạy sau khi hoàn tất Tier mục tiêu (có thể chốt ngay sau Tier A, hoặc A+B, hoặc A+B+C).

### Parallel Opportunities

- **Setup**: `T002` và `T003` chạy song song sau `T001`.
- **Foundational**: `T004` (`glossary.json`) và `T005` (`validate_exercism_vi.py`) chạy song song.
- **US1 Pilot**: `T010` (`pilot-01-medium`) và `T011` (`pilot-02-low`) chạy song song qua 2 fresh subagents.
- **US2–US4 Waves**: Bên trong mỗi wave (`T015`, `T017`, `T018`, `T022`, `T023`, `T027`, `T028`), Orchestrator luôn thả **3–4 batch song song** mỗi sub-wave (3 worker ở `wave-4` để giữ an toàn output token).
- **Polish**: `T030` và `T031` chạy song song.

---

## Parallel Example: Sub-wave Orchestrator Dispatch

```bash
# Phase 3 (US1 — Pilot): spawn đồng thời 2 worker hiệu chuẩn cả Medium và Low
Worker 1 -> batch "pilot-01-medium" | model "Gemini Helium (Medium)" | 2 files
Worker 2 -> batch "pilot-02-low"    | model "Gemini Helium (Low)"    | 6 files

# Phase 4 (US2 — Wave 2): Orchestrator lấy 4 batch pending đầu từ translation/manifest.json
Worker 1 -> batch "w2-001" | model "Gemini Helium (Medium)" | <= 8 files, <= 9500 EN tok
Worker 2 -> batch "w2-002" | model "Gemini Helium (Low)"    | <= 8 files, <= 9500 EN tok
Worker 3 -> batch "w2-003" | model "Gemini Helium (Medium)" | <= 8 files, <= 9500 EN tok
Worker 4 -> batch "w2-004" | model "Gemini Helium (Low)"    | <= 8 files, <= 9500 EN tok
# Sau khi cả 4 worker trả JSON report exit 0 -> cập nhật manifest.json -> git commit checkpoint
```

---

## Implementation Strategy

### MVP First (Khuyên chạy trước)

1. Hoàn tất **Phase 1 (Setup)** + **Phase 2 (Foundational)** (`T001`–`T009`, tốn 0 quota AI dịch).
2. Hoàn tất **Phase 3 (US1 — Pilot)** (`T010`–`T014`, 2 batch / 8 file, ~200k agent token).
3. **DỪNG & ĐÁNH GIÁ**: Kiểm tra giọng văn tiếng Việt, kiểm tra `/usage` thực tế trong `translation/pilot-quota-report.md`, chốt có chạy tiếp Tier A / B / C hay không.

### Incremental Delivery

1. **Mốc 1 (Tier A — Phase 4)**: `wave-2-concept-ex-docs` → `wave-1-concepts-low` → `wave-1-concepts-medium` (212 file, ~3,17M agent token, 1–2 cửa sổ 5h).
2. **Mốc 2 (Tier B — Phase 5)**: `wave-3-practice` (289 file, ~2,59M agent token, 1–2 cửa sổ 5h — có thể chạy trước lát cắt nhỏ 12 batch).
3. **Mốc 3 (Tier C — Phase 6, tuỳ chọn)**: `wave-4-approaches-articles` (188 file, ~2,62M agent token, 2 cửa sổ 5h).
4. **Mốc cuối (Phase 7)**: Tổng kiểm định, `markdownlint-cli2`, xác nhận 0 file `.py` thay đổi và xuất `translation/final-report.md`.
