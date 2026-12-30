# Hướng dẫn

Báo cáo số liệu thống kê IO mạng.

Bạn đang viết một nền tảng [PaaS][paas] và cần một cách để tính phí khách hàng dựa trên mức sử dụng mạng và hệ thống tệp.

Hãy tạo một lớp bao bọc (*wrapper*) cho các kết nối mạng và tệp có thể báo cáo số liệu thống kê IO.
Lớp bao bọc này phải báo cáo:

- Tổng số byte đã đọc/ghi.
- Tổng số thao tác đọc/ghi.

[paas]: https://en.wikipedia.org/wiki/Platform_as_a_service
