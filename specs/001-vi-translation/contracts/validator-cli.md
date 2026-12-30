# Interface Contract: `translation/validate_exercism_vi.py`

**Feature**: `001-vi-translation` | **Date**: 2026-12-30

Script kiểm định cục bộ (0 quota AI) kết hợp bất biến cấu trúc tương thích Exercism (`tech-doc-translate-vi`) và kiểm tra Unicode NFC / calque / register (`vietnamese-tech-writing`).

---

## 1. Command Invocation

```bash
python3 translation/validate_exercism_vi.py [OPTIONS]
```

### Options

| Flag | Required | Default | Description |
|---|---|---|---|
| `--files <path> [...]` | Có (hoặc dùng `--batch-id`) | — | Danh sách đường dẫn file Markdown cần kiểm tra |
| `--batch-id <id>` | Có (hoặc dùng `--files`) | — | Tự động nạp danh sách file và `register` từ `translation/manifest.json` |
| `--manifest <path>` | Không | `translation/manifest.json` | Đường dẫn manifest |
| `--source-ref <git-ref>` | Không | `main` | Git ref chứa bản gốc tiếng Anh (`git show <ref>:<path>`) |
| `--glossary <path>` | Không | `translation/glossary.json` | Đường dẫn bộ thuật ngữ để kiểm tra `banned_calques` và `tone_style` |
| `--register <reg>` | Không | theo manifest hoặc `eng-readme` | Register truyền xuống `validate_copy.py` (`eng-readme` hoặc `eng-impersonal`) |
| `--json` | Không | `false` | Xuất kết quả dạng JSON theo schema `ValidationReport` (trong [data-model.md](../data-model.md)) |
| `--fix-nfc` | Không | `false` | Tự động chuẩn hoá Unicode NFD → NFC tại chỗ trước khi kiểm định |
| `--strict` | Không | `false` | Coi `warning` cũng là lỗi (exit `1`) |

---

## 2. Exit Codes

| Code | Meaning | Action |
|---|---|---|
| `0` | Mọi file pass (0 error; warning được phép nếu không bật `--strict`) | Đánh dấu `FileRecord.status = "validated"` |
| `1` | Có ≥ 1 lỗi cấu trúc, Unicode NFD, calque `error`, đứt link, hoặc sai register | Worker sửa lỗi tại chỗ (tối đa 2 lượt) rồi chạy lại |
| `2` | Lỗi sử dụng/hạ tầng (thiếu file gốc trong git ref, JSON manifest lỗi, không tìm thấy `validate_copy.py`) | Dừng batch và báo Orchestrator xử lý |

---

## 3. Rule IDs

| Rule ID | Severity | Check |
|---|---|---|
| `EX-FENCE-001` | `error` | Số lượng, `info string`, và nội dung từng code fence ```` ``` ```` phải khớp 100% với bản gốc `main` |
| `EX-ADM-001` | `error` | Số lượng và loại wrapper `~~~~exercism/(note\|caution\|advanced)` phải khớp 100% với bản gốc; prose bên trong ĐƯỢC PHÉP dịch |
| `EX-CODE-001` | `error` | Tập hợp inline code spans (`` `...` ``) bị thiếu hoặc bị dịch mất tên định danh so với bản gốc |
| `EX-REF-001` | `error` | Thiếu định nghĩa reference link `[id]: url` hoặc thay đổi URL so với bản gốc |
| `EX-REF-002` | `error` | Định nghĩa `[id]: url` tồn tại nhưng mất tham chiếu sử dụng tường minh `[text][id]` (dấu hiệu dịch shortcut `[id]` mà quên giữ reference) |
| `EX-IMG-001` | `error` | Thay đổi hoặc thiếu `<img src="...">` / `![](url)` |
| `EX-ANCHOR-001` | `error` | Mất thẻ neo `<a id="...">` hoặc `<span id="...">` có sẵn ở bản gốc |
| `EX-NFC-001` | `error` | Tồn tại ký tự Unicode NFD (chưa chuẩn hoá NFC) |
| `EX-CALQUE-001` | `error` / `warn` | Phát hiện từ trong `glossary.json -> banned_calques` (theo severity từng mục) |
| `EX-SENT-001` | `warn` | Vi phạm quy ước `max-one-sentence-per-line` (nâng lên `error` với file có `lint_scoped = true`) |
| `VTW-*` | theo `validate_copy.py` | Toàn bộ rule được phát ra từ `vietnamese-tech-writing/scripts/validate_copy.py --register <reg> --json` |

---

## 4. Example JSON Output (`--json`)

```json
{
  "batch_id": "pilot-02-low",
  "source_ref": "main",
  "checked_files": 6,
  "passed_files": 5,
  "failed_files": 1,
  "results": [
    {
      "path": "concepts/basics/introduction.md",
      "exit_code": 0,
      "errors": [],
      "warnings": [],
      "stats": {
        "fences_src": 2,
        "fences_vi": 2,
        "admonitions_src": 1,
        "admonitions_vi": 1,
        "ref_defs_missing": 0
      }
    },
    {
      "path": "docs/ABOUT.md",
      "exit_code": 1,
      "errors": [
        {
          "rule": "EX-REF-002",
          "line": 14,
          "message": "Reference [python-syllabus] is defined but never referenced; use [văn bản][python-syllabus]."
        }
      ],
      "warnings": [],
      "stats": {
        "fences_src": 0,
        "fences_vi": 0,
        "admonitions_src": 0,
        "admonitions_vi": 0,
        "ref_defs_missing": 0
      }
    }
  ]
}
```
