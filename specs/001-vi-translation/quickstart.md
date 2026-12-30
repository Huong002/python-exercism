# Quickstart: Chạy & Kiểm chứng Luồng Dịch `python-exercism`

**Feature**: `001-vi-translation` | **Date**: 2026-12-30

Hướng dẫn ngắn để chạy kiểm chứng end-to-end sau khi `/speckit-tasks` và `/speckit-implement` sinh xong các file runtime trong `translation/`.

---

## 1. Prerequisites

- Đang ở nhánh `001-vi-translation` với bản gốc tiếng Anh nguyên vẹn trên nhánh `main`.
- Đã cài sẵn `python3`, `git`, và hai skill tại:
  - `/home/tranhuong/.gemini/config/skills/tech-doc-translate-vi/`
  - `/home/tranhuong/.gemini/config/skills/vietnamese-tech-writing/`
- Tài khoản Google AI Pro hỗ trợ `Gemini Helium (Low/Medium)` và `Gemini Hydrogen (Low/Medium)`.

---

## 2. Khởi tạo & Kiểm tra Manifest (Phase 1 Setup)

```bash
git status --short --branch
python3 translation/build_manifest.py --output translation/manifest.json
python3 -c 'import json; m=json.load(open("translation/manifest.json")); print("waves:", len(m["waves"]), "batches:", len(m["batches"]), "files:", len(m["files"]))'
```

**Expected outcome**:
- Tổng số `files` = `943` (trong đó Tier A = `212`, Tier B = `289`, Tier C = `188`, Tier D = `254` có `status: "skipped"`).
- Mọi batch trong `pilot` + Wave 1–4 tuân thủ `len(file_paths) <= 8` và `est_en_tokens <= 9500`.

---

## 3. Kiểm thử Validator Kép trước khi Dịch (0 Quota)

Chạy kiểm định bản gốc chưa dịch so với `main` để xác nhận parser `~~~~exercism/*` và kết nối `validate_copy.py` hoạt động không báo lỗi hạ tầng:

```bash
python3 translation/validate_exercism_vi.py --batch-id pilot-01-medium --json
python3 translation/validate_exercism_vi.py --batch-id pilot-02-low --json
```

**Expected outcome**: exit code `0`, `admonitions_src == admonitions_vi`, không phát sinh lỗi `EX-ADM-001` hay exit code `2`.

---

## 4. Hiệu chuẩn Pilot & Đo Quota Thực tế (`/usage`)

1. Chạy lệnh `/usage` để ghi lại mức `%` ban đầu (`5h_before`, `weekly_before`).
2. Yêu cầu Orchestrator chạy wave `pilot`:
   - `pilot-01-medium` (`Gemini Helium (Medium)`): các file lý thuyết dài (`concepts/basics/about.md`, `exercises/concept/guidos-gorgeous-lasagna/.docs/introduction.md`).
   - `pilot-02-low` (`Gemini Helium (Low)`): các file ngắn/hướng dẫn (`concepts/basics/introduction.md`, `instructions.md`, `hints.md`, `docs/{ABOUT,INSTALLATION,LEARNING}.md`).
3. Kiểm chứng kết quả:

```bash
python3 translation/validate_exercism_vi.py --batch-id pilot-01-medium --json
python3 translation/validate_exercism_vi.py --batch-id pilot-02-low --json
git diff --name-only main -- '*.py'
```

4. Chạy lại `/usage` (`5h_after`, `weekly_after`), ngoại suy:
   - `Tier A ≈ 17 × Δ(pilot)` (tổng 34 batch gồm Pilot).
   - `Tier A+B ≈ 35 × Δ(pilot)` (tổng 71 batch).
   - `Tier A+B+C ≈ 48 × Δ(pilot)` (tổng 97 batch).

Chi tiết schema xem tại [data-model.md](./data-model.md), giao thức CLI xem tại [contracts/validator-cli.md](./contracts/validator-cli.md), và giao thức Orchestrator xem tại [contracts/orchestrator-dispatch.md](./contracts/orchestrator-dispatch.md).

---

## 5. Bước tiếp theo

Chạy `/speckit-tasks` để sinh danh sách tác vụ chi tiết (`specs/001-vi-translation/tasks.md`), sau đó chạy `/speckit-implement` theo từng Wave.
