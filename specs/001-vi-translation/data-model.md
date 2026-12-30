# Mô hình Dữ liệu (Data Model): Hạ tầng Dịch thuật `python-exercism`

**Feature**: `001-vi-translation` | **Date**: 2026-12-30 | **Spec**: [spec.md](./spec.md)

Mọi file dữ liệu runtime được lưu tại `translation/` (UTF-8, chuẩn Unicode NFC).

---

## 1. Entity: `Glossary` (`translation/glossary.json`)

Kho thuật ngữ dùng chung, bắt buộc khoá trước khi khởi chạy bất kỳ worker nào.

| Field | Type | Constraints | Description |
|---|---|---|---|
| `version` | `string` | SemVer (`"1.0.0"`) | Phiên bản bộ thuật ngữ |
| `tone_style` | `string` | enum: `["moi"]` | Quy chuẩn bỏ dấu kiểu mới (`hoà`, `thuỷ`, `xoá`, `huỷ`) |
| `unicode_form` | `string` | enum: `["NFC"]` | Chuẩn hoá Unicode bắt buộc |
| `default_register` | `string` | enum: `["eng-readme", "eng-impersonal"]` | Register mặc định cho tài liệu học viên (`eng-readme`) |
| `tier1_keep_english` | `string[]` | non-empty, unique, case-sensitive | Danh sách keyword/type/thuật ngữ CS giữ nguyên tiếng Anh |
| `tier2_gloss_first` | `object[]` | mỗi phần tử có `{en, vi, note?}` | Thuật ngữ dịch kèm `(*English*)` ở lần giới thiệu chính đầu tiên |
| `tier3_guidance` | `string[]` | non-empty | Quy ước văn phong và cấu trúc câu tiếng Việt |
| `banned_calques` | `object[]` | mỗi phần tử có `{en, calque, prefer, severity}` | Danh sách calque cấm (đồng bộ từ `vietnamese-tech-writing/references/glossary.md`, `severity ∈ {"error", "warn"}`) |

---

## 2. Entity: `TranslationManifest` (`translation/manifest.json`)

Nguồn sự thật duy nhất (single source of truth) quản lý tiến độ dịch, phân chia wave/batch và hỗ trợ resume chính xác sau khi tạm dừng do quota.

| Field | Type | Constraints | Description |
|---|---|---|---|
| `schema_version` | `string` | `"1.0.0"` | Phiên bản schema manifest |
| `source_ref` | `string` | `"main"` | Git ref chứa bản gốc tiếng Anh để validator đối chiếu |
| `target_branch` | `string` | `"001-vi-translation"` | Nhánh chứa bản dịch tiếng Việt |
| `generated_at` | `string` | ISO-8601 UTC | Thời điểm sinh hoặc cập nhật manifest lần cuối |
| `routing` | `RoutingConfig` | required | Cấu hình concurrency và mapping model (`Helium`/`Hydrogen`) |
| `waves` | `Wave[]` | ordered by priority | Danh sách các wave từ `pilot` tới `wave-4-approaches-articles` |
| `batches` | `Batch[]` | unique `batch_id` | Danh sách toàn bộ batch đã đóng gói (≤ 8 file và ≤ 9.500 EN token) |
| `files` | `FileRecord[]` | unique `path` | Danh sách toàn bộ 943 file Markdown (Tier D đánh dấu `skipped`) |

### Sub-entity: `RoutingConfig`

| Field | Type | Constraints | Description |
|---|---|---|---|
| `max_parallel_workers` | `integer` | `1..4` (mặc định `4`, giảm còn `3` khi quota 5h > 60%) | Số subagent worker tối đa chạy đồng thời |
| `max_files_per_batch` | `integer` | `1..8` (mặc định `8`) | Giới hạn số file trong một batch |
| `max_en_tokens_per_batch` | `integer` | `1000..12000` (mặc định `9500`) | Ngân sách token tiếng Anh tối đa mỗi batch |
| `max_worker_fix_attempts` | `integer` | `0..2` (mặc định `2`) | Số lượt sửa tối đa khi validator trả lỗi |
| `quota_pause_threshold_pct` | `integer` | `50..95` (mặc định `75`) | Ngưỡng `%` cửa sổ 5 giờ để Orchestrator dừng cấp batch mới |
| `models.low` | `string` | `"Gemini Helium (Low)"` | Model chính cho batch ngắn/vừa |
| `models.medium` | `string` | `"Gemini Helium (Medium)"` | Model chính cho batch dài/sâu |
| `models.fallback_low` | `string` | `"Gemini Hydrogen (Low)"` | Model dự phòng cho batch `low` |
| `models.fallback_medium` | `string` | `"Gemini Hydrogen (Medium)"` | Model dự phòng cho batch `medium` |

---

## 3. Entity: `Wave`

| Field | Type | Constraints | Description |
|---|---|---|---|
| `wave_id` | `string` | enum: `pilot`, `wave-1-concepts-medium`, `wave-1-concepts-low`, `wave-2-concept-ex-docs`, `wave-3-practice`, `wave-4-approaches-articles` | Định danh wave |
| `tier` | `string` | enum: `["A", "B", "C"]` | Thuộc tầng ưu tiên nào |
| `enabled` | `boolean` | required | `true` cho Tier đang kích hoạt; mặc định bật `pilot` + Tier A |
| `status` | `string` | enum: `pending`, `in_progress`, `paused_quota`, `completed` | Trạng thái tổng thể của wave |
| `batch_ids` | `string[]` | FK → `Batch.batch_id` | Danh sách batch thuộc wave theo thứ tự chạy |
| `checkpoint_commits` | `string[]` | Git SHA strings | Các commit checkpoint đã tạo cho wave |

---

## 4. Entity: `Batch`

| Field | Type | Constraints | Description |
|---|---|---|---|
| `batch_id` | `string` | pattern `^[a-z0-9-]+$` (ví dụ `pilot-01-medium`, `w1m-001`) | Khoá chính duy nhất của batch |
| `wave_id` | `string` | FK → `Wave.wave_id` | Wave chứa batch này |
| `model_tier` | `string` | enum: `["low", "medium"]` | Cấp độ reasoning cần dùng |
| `assigned_model` | `string` | enum: 4 giá trị trong `RoutingConfig.models` | Model được Orchestrator chỉ định |
| `fallback_used` | `boolean` | default `false` | Đã phải chuyển sang `Gemini Hydrogen` hay chưa |
| `register` | `string` | enum: `["eng-readme", "eng-impersonal"]` | Register truyền cho worker và validator |
| `file_paths` | `string[]` | `1 <= len <= 8` | Danh sách đường dẫn tương đối thuộc batch |
| `est_en_tokens` | `integer` | `> 0`, khuyến nghị `<= 9500` | Tổng token tiếng Anh ước tính của batch |
| `status` | `string` | enum: `pending`, `in_progress`, `validated`, `failed` | Trạng thái thực thi batch |
| `worker_conversation_id` | `string \| null` | nullable | Conversation ID của subagent thực thi |
| `error_summary` | `string \| null` | nullable | Tóm tắt lỗi nếu `failed` |

---

## 5. Entity: `FileRecord`

| Field | Type | Constraints | Description |
|---|---|---|---|
| `path` | `string` | unique, relative POSIX path (ví dụ `concepts/basics/about.md`) | Đường dẫn file Markdown từ gốc repo |
| `tier` | `string` | enum: `["A", "B", "C", "D"]` | Phân tầng ưu tiên |
| `wave_id` | `string \| null` | nullable cho Tier D | Wave được gán |
| `batch_id` | `string \| null` | nullable cho Tier D | Batch được gán |
| `register` | `string` | enum: `["eng-readme", "eng-impersonal"]` | Register bắt buộc |
| `en_chars` | `integer` | `>= 0` | Số ký tự bản gốc tiếng Anh |
| `est_en_tokens` | `integer` | `>= 0` (`round(en_chars / 3.8)`) | Ước tính token tiếng Anh |
| `lint_scoped` | `boolean` | default `false` | `true` nếu file nằm trong `globs` của `.markdownlint-cli2.yaml` |
| `status` | `string` | enum: `pending`, `in_progress`, `translated`, `validated`, `failed`, `skipped` | Trạng thái xử lý |
| `validator_exit` | `integer \| null` | `0`, `1`, `2`, hoặc `null` | Mã thoát lần chạy `validate_exercism_vi.py` gần nhất |
| `attempts` | `integer` | `>= 0` | Số lượt dịch/sửa đã thực hiện |
| `model_used` | `string \| null` | nullable | Model đã thực sự dịch file |
| `updated_at` | `string \| null` | ISO-8601 UTC hoặc `null` | Thời điểm cập nhật trạng thái gần nhất |

### Sơ đồ chuyển trạng thái `FileRecord.status`

```mermaid
stateDiagram-v2
    [*] --> skipped: tier == D (out of scope)
    [*] --> pending: tier in {A, B, C}
    pending --> in_progress: Orchestrator assigns batch
    in_progress --> translated: Worker finishes write_file
    in_progress --> failed: Worker error / timeout
    translated --> validated: validate_exercism_vi.py exit == 0
    translated --> in_progress: exit != 0 and attempts <= 2
    translated --> failed: exit != 0 and attempts > 2
    failed --> pending: Orchestrator schedules retry or fallback model
    validated --> [*]
```

---

## 6. Entity: `ValidationReport` (stdout JSON của `validate_exercism_vi.py`)

| Field | Type | Constraints | Description |
|---|---|---|---|
| `batch_id` | `string \| null` | nullable | ID batch nếu chạy với `--batch-id` |
| `source_ref` | `string` | `"main"` | Git ref dùng để lấy bản gốc |
| `checked_files` | `integer` | `>= 0` | Tổng số file đã kiểm tra |
| `passed_files` | `integer` | `>= 0` | Số file exit code `0` |
| `failed_files` | `integer` | `>= 0` | Số file có ≥ 1 lỗi `error` |
| `results` | `FileValidationResult[]` | required | Danh sách kết quả chi tiết từng file |

Mỗi phần tử `FileValidationResult` gồm: `path`, `exit_code` (`0`/`1`/`2`), `errors[]` (`{rule, line, message}`), `warnings[]` (`{rule, line, message}`), và `stats` (`fences_src`, `fences_vi`, `admonitions_src`, `admonitions_vi`, `ref_defs_missing`).
