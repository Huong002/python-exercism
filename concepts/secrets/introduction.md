# Giới thiệu

Một khái niệm trước đó đã thảo luận về module [concept:python/random](), vốn tạo ra [số giả ngẫu nhiên][pseudo-random-numbers] và các cách sắp xếp ngẫu nhiên cho `list`.

Module [`secrets`][secrets] có một số chức năng trùng lặp với `random`, nhưng hai module này được thiết kế với các mức ưu tiên rất khác nhau.

- `random` được tối ưu hoá để đạt hiệu năng cao trong mô hình hoá và mô phỏng, với khả năng tạo số giả ngẫu nhiên ở mức "đủ tốt".
- `secrets` được thiết kế để an toàn về mặt mật mã học cho các ứng dụng như băm mật khẩu, tạo token bảo mật và xác thực tài khoản.

Chi tiết thêm về lý do cần bổ sung module `secrets` được trình bày trong [PEP 506][PEP506].

Nếu bạn đang viết các ứng dụng nhạy cảm về bảo mật, chắc chắn bạn sẽ muốn đọc [tài liệu đầy đủ][secrets], nơi cung cấp thêm lời khuyên và ví dụ.

[PEP506]: https://peps.python.org/pep-0506/
[pseudo-random-numbers]: https://www.khanacademy.org/computing/computer-science/cryptography/crypt/v/random-vs-pseudorandom-number-generators
[secrets]: https://docs.python.org/3/library/secrets.html
