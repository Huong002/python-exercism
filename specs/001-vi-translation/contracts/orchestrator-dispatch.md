# Interface Contract: Orchestrator ↔ Translation Worker

**Feature**: `001-vi-translation` | **Date**: 2026-12-30

Quy định giao thức phân bổ batch giữa Orchestrator và các subagent worker (`Gemini Helium` / `Gemini Hydrogen`) nhằm tối ưu chất lượng dịch thuật và giữ chi phí quota ở mức tối thiểu.

---

## 1. Orchestrator Responsibilities

1. **Đọc hàng đợi từ `translation/manifest.json`**: chọn các batch có `status == "pending"` thuộc wave đang bật (`enabled == true`).
2. **Kiểm soát song song (`max_parallel_workers`)**:
   - Bình thường: tối đa **4 worker song song** mỗi sub-wave.
   - Khi cửa sổ quota 5 giờ đạt **60–74%**: giảm xuống **3 worker song song**.
   - Khi cửa sổ quota 5 giờ đạt **≥ 75%** (`quota_pause_threshold_pct`): KHÔNG thả sub-wave mới, hoàn tất/commit các batch đang chạy, đánh dấu wave là `paused_quota`, và báo người dùng kiểm tra `/usage` + điểm resume.
3. **Định tuyến model**:
   - `model_tier == "low"` → `Gemini Helium (Low)`; fallback → `Gemini Hydrogen (Low)`.
   - `model_tier == "medium"` → `Gemini Helium (Medium)`; fallback → `Gemini Hydrogen (Medium)`.
4. **Cập nhật trạng thái & checkpoint**:
   - Chờ toàn bộ sub-wave hoàn thành.
   - Kiểm tra báo cáo JSON từng worker (không tin báo cáo tự miệng nếu thiếu `exit_code == 0`).
   - Cập nhật `translation/manifest.json` (`status`, `validator_exit`, `attempts`, `model_used`, `fallback_used`, `updated_at`).
   - Chạy kiểm tra an toàn: `git diff --name-only main -- '*.py'` (phải rỗng).
   - Thực hiện `git add` các file đã `validated` + `translation/manifest.json` và `git commit -m "chore(i18n): validate <wave_id> sub-wave <n>"`.

---

## 2. Worker Input Parameters

Mỗi fresh subagent worker nhận đúng một payload gọn (không truyền lịch sử các batch trước):

| Parameter | Type | Description |
|---|---|---|
| `batch_id` | `string` | Ví dụ `w1m-003` |
| `files` | `string[]` | 1–8 đường dẫn tương đối (`≤ 9.500 EN token`) |
| `register` | `string` | `eng-readme` hoặc `eng-impersonal` |
| `model` | `string` | `Gemini Helium (Low/Medium)` hoặc `Gemini Hydrogen (Low/Medium)` |
| `glossary_path` | `string` | `translation/glossary.json` |
| `validator_cmd` | `string` | `python3 translation/validate_exercism_vi.py --batch-id <batch_id> --json` |

---

## 3. Worker 3-Turn Execution Budget

| Turn | Required Action | Anti-Pattern Prohibited |
|---|---|---|
| **Turn 1** | Gọi song song `read_file` cho toàn bộ `files[]` và `translation/glossary.json` | Đọc tuần tự từng file; quét toàn repo hoặc đọc file ngoài batch |
| **Turn 2** | Gọi song song `write_file` (overwrite) ghi bản dịch tiếng Việt cho toàn bộ `files[]`, tuân thủ 100% Hiến pháp (code invariants, `~~~~exercism/*`, reference links `[vi][ref]`, NFC, kiểu mới, 1 câu/dòng, glossary 3 tầng) | Sửa file `.py`, `config.json`, `links.json`; dịch code fence; dùng calque |
| **Turn 3** | Chạy `validator_cmd`. Nếu có lỗi, sửa đúng file lỗi (tối đa **2 lượt sửa**). Kết thúc bằng đúng 1 khối JSON tóm tắt | In lại nội dung bản dịch dài dòng ra phản hồi cuối; lặp sửa quá 2 lần |

---

## 4. Worker Output Contract (JSON ONLY)

Worker PHẢI trả về JSON ngắn gọn đúng schema sau (không kèm trích đoạn file):

```json
{
  "batch_id": "w1m-003",
  "model_used": "Gemini Helium (Medium)",
  "status": "validated",
  "validator_exit": 0,
  "fix_attempts": 0,
  "files": [
    {"path": "concepts/lists/about.md", "status": "validated", "errors": 0, "warnings": 0}
  ],
  "notes": ""
}
```

- `status`: `"validated"` nếu mọi file đạt `validator_exit == 0`; ngược lại `"failed"`.
- `notes`: tối đa 1 câu nếu cần báo Orchestrator về thuật ngữ mới hoặc lỗi cần xử lý thủ công.

---

## 5. Worker Prompt Template

```text
Bạn là worker dịch thuật EN → VI cho repo /home/tranhuong/Documents/ps/python-exercism (nhánh 001-vi-translation).
Batch: {batch_id} | Register: {register}
Files ({file_count}): {files_json}

Quy tắc bắt buộc (từ tech-doc-translate-vi & vietnamese-tech-writing):
1. Turn 1: Đọc song song translation/glossary.json và toàn bộ files trong batch.
2. Turn 2: Ghi đè bản dịch tiếng Việt song song cho từng file:
   - Giữ nguyên 100% code fence (```...```), info string, inline code (`...`), URL, <a id>, <img src>.
   - Giữ nguyên thẻ mở/đóng ~~~~exercism/note|caution|advanced nhưng dịch prose bên trong.
   - Đổi shortcut reference link [id] thành [văn bản tiếng Việt][id] để không đứt [id]: url.
   - Thuật ngữ Tier 1 giữ tiếng Anh; Tier 2 dịch + (*English*) lần đầu trong file; cấm mọi calque trong glossary.
   - Unicode NFC, bỏ dấu kiểu mới (hoà, thuỷ, xoá, huỷ), register "{register}", 1 câu / 1 dòng.
   - KHÔNG sửa file .py, config.json, hay file ngoài batch.
3. Turn 3: Chạy `python3 translation/validate_exercism_vi.py --batch-id {batch_id} --json`.
   - Nếu exit != 0, chỉ sửa các file lỗi và chạy lại (tối đa 2 lượt sửa).
   - Trả về DUY NHẤT JSON tóm tắt theo contract orchestrator-dispatch.md. KHÔNG in lại nội dung file đã dịch.
```

---

## 6. Retry & Fallback Policy

| Failure Scenario | Orchestrator Action |
|---|---|
| `Gemini Helium` báo lỗi rate-limit / capacity / timeout | Chờ ngắn hoặc đánh dấu `fallback_used = true`, giao lại nguyên batch cho `Gemini Hydrogen` cùng cấp (`Low`/`Medium`) |
| `validator_exit == 1` sau 2 lượt sửa của worker | Giữ `status = "failed"`, ghi `error_summary`; Orchestrator đưa vào hàng đợi retry bằng `Gemini Hydrogen (Medium)` ở cuối wave hoặc báo người dùng duyệt |
| `validator_exit == 2` (lỗi hạ tầng/script) | Dừng toàn bộ sub-wave ngay lập tức để sửa script/manifest trước khi tốn thêm quota |
