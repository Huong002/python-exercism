# Hạ tầng Dịch thuật `python-exercism` (EN → VI)

Thư mục này chứa cấu hình thuật ngữ, trạng thái điều phối batch, và script kiểm định cục bộ (0 quota AI) cho nhánh `001-vi-translation`.

---

## 1. Hằng số Đường dẫn Hai Skill Dịch thuật (đã xác minh)

```python
TECH_DOC_TRANSLATE_SKILL = "/home/tranhuong/.gemini/config/skills/tech-doc-translate-vi/SKILL.md"
TECH_DOC_TRANSLATE_VALIDATOR = "/home/tranhuong/.gemini/config/skills/tech-doc-translate-vi/scripts/validate_translation.py"

VIETNAMESE_TECH_WRITING_SKILL = "/home/tranhuong/.gemini/config/skills/vietnamese-tech-writing/SKILL.md"
VIETNAMESE_TECH_WRITING_VALIDATOR = "/home/tranhuong/.gemini/config/skills/vietnamese-tech-writing/scripts/validate_copy.py"
```

- `tech-doc-translate-vi`: quy định chính sách thuật ngữ 3 tầng, bất biến code/anchor/reference-link, và kiểm định cấu trúc Markdown đối chiếu bản gốc `main`.
- `vietnamese-tech-writing`: quy định register (`eng-readme` cho tài liệu học viên, `eng-impersonal` cho tài liệu đặc tả/nội bộ), chuẩn hoá Unicode NFC, bỏ dấu kiểu mới (`hoà`, `thuỷ`, `xoá`, `huỷ`), và blocklist calque.

Cả hai script validator đã được kiểm tra `--help` và thoát với mã `0`.

---

## 2. Cấu trúc Thư mục Dự kiến (Phase 2)

```text
translation/
├── README.md                  # Tài liệu này (Phase 1)
├── glossary.json              # Kho thuật ngữ Python 3 tầng + blocklist calque đã khoá (T004)
├── validate_exercism_vi.py    # Validator kép tương thích ~~~~exercism/* + validate_copy.py (T005)
├── build_manifest.py          # Script sinh manifest deterministic <= 8 file & <= 9500 EN tok/batch (T006)
├── manifest.json              # Bảng trạng thái toàn bộ 943 file, wave và batch (T007)
└── orchestrate_waves.py       # Helper chọn sub-wave, sinh payload worker, cập nhật manifest (T008)
```

---

## 3. Lệnh Vận hành Chính (sau khi hoàn tất Phase 2)

```bash
# Sinh / cập nhật manifest (giữ nguyên trạng thái các file đã validated)
python3 translation/build_manifest.py --output translation/manifest.json

# Kiểm định 1 batch cụ thể đối chiếu bản gốc trên nhánh main
python3 translation/validate_exercism_vi.py --batch-id pilot-01-medium --json
python3 translation/validate_exercism_vi.py --batch-id pilot-02-low --json

# Đảm bảo không có file .py nào bị thay đổi
git diff --name-only main -- '*.py'
```

---

## 4. Tài liệu Thiết kế & Hợp đồng

- Hiến pháp dự án: [constitution.md](../.specify/memory/constitution.md)
- Đặc tả tính năng: [spec.md](../specs/001-vi-translation/spec.md)
- Kế hoạch triển khai: [plan.md](../specs/001-vi-translation/plan.md)
- Danh sách tác vụ: [tasks.md](../specs/001-vi-translation/tasks.md)
- Hợp đồng validator CLI: [validator-cli.md](../specs/001-vi-translation/contracts/validator-cli.md)
- Hợp đồng Orchestrator ↔ Worker: [orchestrator-dispatch.md](../specs/001-vi-translation/contracts/orchestrator-dispatch.md)
- Hướng dẫn kiểm chứng end-to-end: [quickstart.md](../specs/001-vi-translation/quickstart.md)
