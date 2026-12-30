# Hướng dẫn

Nhiệm vụ của bạn là tìm các quy luật trong chuỗi chữ số dài của tín hiệu được mã hoá.

Kỹ thuật mà bạn sẽ sử dụng ở đây được gọi là tích chuỗi lớn nhất (*largest series product*).

Trước tiên, hãy cùng định nghĩa một vài thuật ngữ.

- **input** (đầu vào): chuỗi chữ số mà bạn cần phân tích
- **series** (chuỗi con): một chuỗi các chữ số liền kề nhau (đứng ngay cạnh nhau) nằm trong đầu vào
- **span** (độ dài cửa sổ): số lượng chữ số trong mỗi chuỗi con
- **product** (tích): kết quả thu được khi bạn nhân các số với nhau

Hãy cùng xem xét một ví dụ với đầu vào `"63915"`.

- Để tạo một chuỗi con, hãy lấy các chữ số liền kề trong đầu vào ban đầu.
- Nếu bạn làm việc với độ dài cửa sổ là `3`, sẽ có ba chuỗi con có thể có:
  - `"639"`
  - `"391"`
  - `"915"`
- Sau đó, chúng ta cần tính tích của từng chuỗi con:
  - Tích của chuỗi con `"639"` là 162 (`6 × 3 × 9 = 162`)
  - Tích của chuỗi con `"391"` là 27 (`3 × 9 × 1 = 27`)
  - Tích của chuỗi con `"915"` là 45 (`9 × 1 × 5 = 45`)
- 162 lớn hơn cả 27 và 45, vì vậy tích chuỗi lớn nhất của `"63915"` đến từ chuỗi con `"639"`.
  Do đó, đáp án là **162**.
