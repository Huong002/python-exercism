# Hướng dẫn

Hãy triển khai một hệ thống phản ứng (*reactive system*) cơ bản.

Lập trình phản ứng là một mô hình lập trình tập trung vào cách các giá trị được tính toán theo nhau, cho phép thay đổi ở một giá trị tự động lan truyền sang các giá trị khác, giống như trong bảng tính.

Hãy triển khai một hệ thống phản ứng cơ bản gồm các ô có giá trị gán được (ô "input") và các ô có giá trị được tính toán từ các ô khác (ô "compute").
Hãy triển khai cơ chế cập nhật sao cho khi một giá trị đầu vào thay đổi, các giá trị sẽ lan truyền để đạt tới một trạng thái ổn định mới của hệ thống.

Ngoài ra, các ô compute cần cho phép đăng ký callback thông báo thay đổi.
Hãy gọi các callback của một ô khi giá trị của ô đó ở trạng thái ổn định mới khác với trạng thái ổn định trước đó.
