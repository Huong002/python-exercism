# Hướng dẫn

Tìm kiếm trong các tệp những dòng khớp với chuỗi tìm kiếm và trả về tất cả các dòng khớp.

Lệnh [`grep`][grep] trên Unix tìm kiếm trong các tệp những dòng khớp với một biểu thức chính quy (*regular expression*).
Nhiệm vụ của bạn là triển khai một lệnh `grep` đơn giản hoá, hỗ trợ tìm kiếm các chuỗi cố định.

Lệnh `grep` nhận ba đối số (*argument*):

1. Chuỗi cần tìm kiếm.
2. Không hoặc nhiều cờ (flag) để tuỳ chỉnh hành vi của lệnh.
3. Một hoặc nhiều tệp để tìm kiếm bên trong.

Sau đó lệnh đọc nội dung của các tệp đã chỉ định (theo đúng thứ tự đã chỉ định), tìm các dòng chứa chuỗi tìm kiếm, và cuối cùng trả về những dòng đó theo thứ tự tìm thấy.
Khi tìm kiếm trong nhiều tệp, mỗi dòng khớp sẽ được thêm tên tệp và dấu hai chấm (':') ở phía trước.

## Các cờ (Flags)

Lệnh `grep` hỗ trợ các cờ sau:

- `-n` Thêm số dòng và dấu hai chấm (':') vào trước mỗi dòng trong đầu ra, đặt số dòng sau tên tệp (nếu có).
- `-l` Chỉ xuất tên của các tệp chứa ít nhất một dòng khớp.
- `-i` Khớp bằng cách so sánh không phân biệt chữ hoa chữ thường.
- `-v` Đảo ngược chương trình -- thu thập tất cả các dòng không khớp.
- `-x` Chỉ tìm các dòng mà chuỗi tìm kiếm khớp với toàn bộ dòng.

[grep]: https://pubs.opengroup.org/onlinepubs/9699919799/utilities/grep.html
