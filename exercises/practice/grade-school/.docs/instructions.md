# Hướng dẫn

Cho tên của các học sinh cùng với khối lớp mà các em đang học, hãy tạo danh sách lớp (roster) cho nhà trường.

Cuối cùng, bạn sẽ có thể:

- Thêm tên một học sinh vào danh sách của một khối lớp:
  - "Thêm Jim vào lớp 2."
  - "Được."
- Lấy danh sách tất cả học sinh đã đăng ký trong một khối lớp:
  - "Những học sinh nào đang học lớp 2?"
  - "Hiện tại chúng ta chỉ có Jim."
- Lấy danh sách đã sắp xếp của tất cả học sinh ở mọi khối lớp.
  Các khối lớp cần được sắp xếp theo thứ tự 1, 2, 3, v.v., và học sinh trong mỗi khối lớp cần được sắp xếp theo thứ tự bảng chữ cái của tên.
  - "Hiện tại có những ai đang theo học ở trường?"
  - "Để tôi nghĩ xem.
    Chúng ta có Anna, Barb và Charlie ở lớp 1, Alex, Peter và Zoe ở lớp 2, và Jim ở lớp 5.
    Vậy câu trả lời là: Anna, Barb, Charlie, Alex, Peter, Zoe và Jim."

Lưu ý rằng tất cả học sinh của chúng ta đều chỉ có một tên (thị trấn nhỏ mà, bạn mong đợi gì chứ?), và mỗi học sinh không thể được thêm nhiều hơn một lần vào một khối lớp hoặc vào danh sách chung.
Nếu một bài kiểm thử cố gắng thêm cùng một học sinh nhiều hơn một lần, phần triển khai của bạn nên báo hiệu rằng điều này không hợp lệ.
