# Hướng dẫn

Nhiệm vụ của bạn là triển khai các tài khoản ngân hàng hỗ trợ việc mở/đóng tài khoản, rút tiền và gửi tiền.

Vì tài khoản ngân hàng có thể được truy cập theo nhiều cách khác nhau (internet, điện thoại di động, khấu trừ tự động), phần mềm ngân hàng của bạn phải cho phép truy cập tài khoản một cách an toàn từ nhiều thread/process (thuật ngữ tuỳ thuộc vào ngôn ngữ lập trình của bạn) chạy song song (*parallel*).
Ví dụ, có thể có nhiều giao dịch gửi và rút tiền diễn ra song song; bạn cần đảm bảo không xảy ra [race conditions][wikipedia] giữa thời điểm đọc số dư tài khoản và thời điểm cập nhật số dư mới.

Phải có khả năng đóng tài khoản; mọi thao tác trên tài khoản đã đóng đều phải thất bại.

[wikipedia]: https://en.wikipedia.org/wiki/Race_condition#In_software
