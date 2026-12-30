# Hiến pháp Dự án: Việt hoá Exercism Python Track (`python-exercism`)

## Core Principles

### I. Bất biến Cú pháp, Code và Kiểm thử (NON-NEGOTIABLE)

- KHÔNG sửa đổi bất kỳ file `.py` nào (code mẫu, stub, `*_test.py`), các khoá định danh (`slug`, `uuid`, key cấu trúc) trong `config.json`, hoặc URL trong `links.json` và Markdown.
- Giữ nguyên tuyệt đối 100% nội dung bên trong code fence ```` ``` ```` (kèm info string như `python`, `sh`, `text`) và inline code spans (`` `...` ``). Không dịch tên biến, tên hàm, tên hằng, hoặc traceback mẫu trong code block.
- Giữ nguyên thẻ mở/đóng Exercism admonition (`~~~~exercism/note`, `~~~~exercism/caution`, `~~~~exercism/advanced`), nhưng CHO PHÉP dịch phần văn xuôi (prose) bên trong các khối này và giữ nguyên các code block ```` ``` ```` lồng bên trong.
- Chuyển mọi shortcut reference link `[id]` sang cú pháp tham chiếu tường minh `[văn bản tiếng Việt][id]` để bảo toàn định nghĩa `[id]: url` ở cuối tài liệu.
- Giữ nguyên các thẻ neo `<a id="..."></a>`, `<span id="..."></span>`, đường dẫn `<img src="...">`, và thêm `<a id="original-english-slug"></a>` ngay phía trên heading được dịch nếu chưa có anchor ID tương ứng.

### II. Chính sách Thuật ngữ Python 3 Tầng & Chống Calque

- Mọi worker PHẢI sử dụng chung một file `translation/glossary.json` đã khoá trước khi chạy dịch song song.
- **Tier 1 — Giữ nguyên tiếng Anh**: keyword, built-in type và thuật ngữ lập trình/Python chuẩn (`def`, `class`, `lambda`, `yield`, `async`/`await`, `int`, `float`, `str`, `bool`, `list`, `tuple`, `dict`, `set`, `None`, `docstring`, `decorator`, `generator`, `iterator`, `comprehension`, `slice`, `unpacking`, `traceback`, `namespace`, `scope`, `module`, `package`, `duck typing`, `type hints`, `snake_case`, `PEP 8`, `pytest`, `commit`, `merge`, `build`, `debug`, `release`, `bug`, `pull request`, `endpoint`, `timeout`, `rollback`, `hotfix`).
- **Tier 2 — Dịch kèm chú thích `(*English*)` ở lần xuất hiện chính đầu tiên**: *bất biến* (*immutable*), *khả biến* (*mutable*), *khả lặp* (*iterable*), *ngoại lệ* (*exception*), *tham số* (*parameter*), *đối số* (*argument*), *biểu thức* (*expression*), *câu lệnh* (*statement*), *thừa kế* (*inheritance*), *đệ quy* (*recursion*), *đồng thời* (*concurrency*), *bất đồng bộ* (*asynchronous*). Sau lần giới thiệu đầu tiên, dùng nhất quán một dạng đã chọn trong `glossary.json`.
- **Tier 3 — Dịch tự nhiên sang tiếng Việt**: toàn bộ văn xuôi giải thích, ví dụ sư phạm, tiêu đề, hướng dẫn bài tập, ghi chú và alt text.
- **Không chấp nhận calque dịch máy**: cấm tuyệt đối các từ trong blocklist của `vietnamese-tech-writing` (`cam kết` cho `commit`, `con bọ` cho `bug`, `lát cắt`/`chỉ lát` cho `slice`, `yêu cầu kéo` cho `pull request`, `điểm cuối` cho `endpoint`, `triển khai đến sản xuất`, `cuộn lại`, `hết giờ` cho `timeout`, v.v.).

### III. Văn phong (Register), Unicode NFC & Quy chuẩn Exercism Markdown

- **Register `eng-readme`** (`bạn` / `chúng ta`, thân thiện, rõ ràng): bắt buộc cho toàn bộ tài liệu học viên (`concepts/`, `exercises/*/.docs/`, student `docs/`, `exercises/shared/`, `README.md`).
- **Register `eng-impersonal`** (phi nhân xưng, không dùng `bạn`): bắt buộc cho tài liệu đặc tả/maintainer nếu dịch (Tier D) và các tài liệu kế hoạch/kiến trúc nội bộ.
- Toàn bộ file tiếng Việt PHẢI lưu ở chuẩn **Unicode NFC** (ký tự dựng sẵn như `ế` U+1EBF).
- Thống nhất bỏ dấu **kiểu mới** trên toàn dự án (`hoà`, `thuỷ`, `xoá`, `huỷ`, `toàn`, `quý`).
- Chèn đúng 1 khoảng trắng trước và sau inline code `` `...` `` hoặc từ tiếng Anh đứng giữa câu tiếng Việt (trừ trước dấu câu).
- Giữ quy ước **1 câu / 1 dòng** (`max-one-sentence-per-line`) của `docs/MARKDOWN.md` và `.markdownlint-cli2.yaml`.

### IV. Điều phối Orchestrator theo Wave/Batch & Kiểm soát Quota

- Tuyệt đối KHÔNG dịch hàng chục file liên tiếp trong một phiên hội thoại kéo dài (tránh phình context $O(N^2)$ làm đội token gấp 5–10 lần).
- Orchestrator PHẢI chia nhỏ phạm vi thành các **Wave** và **Batch** độc lập gồm **6–8 file (~8–10k EN token)**, cấp cho mỗi batch một subagent worker mới với ngân sách **tối đa 3 lượt** (đọc song song → ghi song song → chạy validator & trả báo cáo JSON rút gọn, KHÔNG in lại nội dung file).
- Điều phối song song tối đa **3–4 worker cùng lúc** (hạ xuống 3 khi quota cửa sổ 5 giờ > 60%).
- Phân luồng model tối ưu cho gói **Google AI Pro**:
  - **`Gemini Helium (Low)`**: mặc định cho batch ngắn/vừa (`concepts/*/introduction.md`, `exercises/practice/*/.docs/*`, `hints.md`).
  - **`Gemini Helium (Medium)`**: cho batch lý thuyết dài/phân tích sâu (`concepts/*/about.md`, `exercises/concept/*/.docs/introduction.md`, `.approaches/`, `.articles/`).
  - **`Gemini Hydrogen (Low/Medium)`**: dự phòng tự động (fallback) khi `Gemini Helium` quá tải, lỗi quota/capacity, hoặc cần so sánh đối chiếu chất lượng ở bước Pilot.
- Giữa các sub-wave phải tạo `git commit` checkpoint và kiểm tra `/usage` để đảm bảo an toàn cho hạn mức cuộn **5 giờ** và **hàng tuần**.

### V. Cổng Kiểm định Tự động Kép (Zero-Quota Validation Gate)

- Mọi file đã dịch PHẢI đi qua script kiểm định cục bộ `translation/validate_exercism_vi.py` (kết hợp kiểm tra bất biến cấu trúc tương thích Exercism + `validate_copy.py --register <reg>` từ skill `vietnamese-tech-writing`) với **exit code `0`** trước khi chuyển trạng thái trong `translation/manifest.json` sang `validated`.
- Các kiểm tra cục bộ tốn **0 quota AI**; nếu phát hiện lỗi cấu trúc, NFC hoặc calque, worker chỉ được tối đa **2 lượt sửa lỗi** trước khi trả trạng thái `failed` để Orchestrator xử lý hoặc chuyển fallback model.

## Governance

- Hiến pháp này có hiệu lực cao hơn mọi hướng dẫn dịch thuật mặc định khi thực hiện dự án dịch `python-exercism`.
- Mọi thay đổi về danh mục thuật ngữ (`translation/glossary.json`), phân chia Tier, hoặc giới hạn concurrency/model đều phải được ghi nhận lại trong `specs/001-vi-translation/` và commit riêng.
- Mọi PR/merge từ nhánh `001-vi-translation` về nhánh chính phải vượt qua cổng kiểm tra `git diff --stat` (xác nhận 0 file `.py` bị sửa) và validator hàng loạt với 0 lỗi.

**Version**: 1.0.0 | **Ratified**: 2026-12-30 | **Last Amended**: 2026-12-30
