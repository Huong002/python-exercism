# Báo cáo Hiệu chuẩn Pilot & Ngoại suy Quota (`001-vi-translation`)

**Ngày ghi nhận**: 2026-12-30  
**Nhánh**: `001-vi-translation`  
**Register kiểm định**: `eng-readme`  
**Validator**: `python3 translation/validate_exercism_vi.py --batch-id <id> --json`

---

## 1. Kết quả Chạy Pilot (2 Batch / 8 File)

| Batch | Model đã dùng | Số file | EN Token ước tính | Lượt sửa (`fix_attempts`) | Validator Exit | Lỗi | Cảnh báo |
|---|---|---:|---:|---:|---:|---:|---:|
| `pilot-01-medium` | `Gemini Helium (Medium)` | 2 | 6.538 | 0 | `0` | 0 | 2 (`VTW-LAW001`: "duy nhất") |
| `pilot-02-low` | `Gemini Helium (Low)` | 6 | 6.281 | 0 | `0` | 0 | 3 (`VTW-LAW001`: "tốt nhất", "duy nhất") |
| **Tổng Pilot** | `Helium Medium + Low` | **8** | **12.819** | **0** | **`0`** | **0** | **5** |

### Chi tiết từng file

| File | Batch | `fences_src`/`vi` | `admonitions_src`/`vi` | `ref_defs_missing` | Trạng thái |
|---|---|---:|---:|---:|---|
| `concepts/basics/about.md` | `pilot-01-medium` | 10 / 10 | 1 / 1 | 0 | `validated` |
| `exercises/concept/guidos-gorgeous-lasagna/.docs/introduction.md` | `pilot-01-medium` | 8 / 8 | 1 / 1 | 0 | `validated` |
| `concepts/basics/introduction.md` | `pilot-02-low` | 6 / 6 | 0 / 0 | 0 | `validated` |
| `docs/ABOUT.md` | `pilot-02-low` | 0 / 0 | 0 / 0 | 0 | `validated` |
| `docs/INSTALLATION.md` | `pilot-02-low` | 0 / 0 | 0 / 0 | 0 | `validated` |
| `docs/LEARNING.md` | `pilot-02-low` | 0 / 0 | 0 / 0 | 0 | `validated` |
| `exercises/concept/guidos-gorgeous-lasagna/.docs/hints.md` | `pilot-02-low` | 0 / 0 | 0 / 0 | 0 | `validated` |
| `exercises/concept/guidos-gorgeous-lasagna/.docs/instructions.md` | `pilot-02-low` | 5 / 5 | 1 / 1 | 0 | `validated` |

Ghi chú bất biến:
- `git diff --name-only main -- 'exercises/**/*.py' 'tests/**/*.py' config.json`: **rỗng** (0 file bài tập Python và 0 khoá `config.json` bị sửa).
- Các cảnh báo `VTW-LAW001` là kết quả dịch sát ngữ nghĩa gốc (`only once`, `best`, `single`), không phải tuyên bố quảng cáo.
- 5 file `.py` xuất hiện khi chạy `git diff --name-only main -- '*.py'` là hạ tầng sẵn có từ các commit trước (`translation/*.py`, `scripts/build_mdbook_src.py`, `.specify/scripts/bash/markdown_sections.py`), không có file Python mới nào bị sửa trong đợt Pilot.

---

## 2. Ghi nhận `/usage` Thực tế (Người dùng điền)

Lệnh `/usage` chạy trực tiếp trong CLI người dùng; điền số liệu trước và sau Pilot vào bảng dưới đây:

| Chỉ số | Trước Pilot | Sau Pilot | Chênh lệch (`Δ`) |
|---|---:|---:|---:|
| Cửa sổ cuộn 5 giờ (`5h%`) | *(điền `5h_before`)* | *(điền `5h_after`)* | `Δ5h%` |
| Hạn mức tuần (`weekly%`) | *(điền `weekly_before`)* | *(điền `weekly_after`)* | `Δweekly%` |

---

## 3. Công thức Ngoại suy Quota cho Các Wave Tiếp theo

| Phạm vi | Tổng Batch | Tổng File | Công thức ngoại suy từ `Δ(pilot)` | EN Token ước tính |
|---|---:|---:|---|---:|
| **Tier A** (gồm Pilot) | 34 | 212 | `≈ 17 × Δ(pilot)` | 188.926 |
| **Tier A + B** | 71 | 501 | `≈ 35 × Δ(pilot)` | 283.694 |
| **Tier A + B + C** | 97 | 689 | `≈ 48 × Δ(pilot)` | 453.610 |

*(Với Tier A, còn 32 batch / 204 file chưa dịch: `wave-2-concept-ex-docs` 13 batch, `wave-1-concepts-low` 9 batch, `wave-1-concepts-medium` 10 batch.)*

---

## 4. Cổng Duyệt `T014`

Trước khi chạy Phase 4 (`wave-2-concept-ex-docs`):
1. Rà soát giọng văn và thuật ngữ trên 8 file Pilot; ghi nhận điều chỉnh vào `translation/glossary.json` nếu cần.
2. Kiểm tra `/usage` và xác nhận ngưỡng an toàn (`< 75%` cửa sổ 5 giờ).
3. Xác nhận tiếp tục triển khai Tier A (hoặc thu hẹp / mở rộng thêm Tier B/C).
