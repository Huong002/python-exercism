<a id="about"></a>
# Giới thiệu

Một concept trước đó đã thảo luận về module [concept:python/random](), vốn tạo ra [số giả ngẫu nhiên][pseudo-random-numbers] và các thứ tự danh sách giả ngẫu nhiên.

Module [`secrets`][secrets] có một số chức năng trùng lặp với `random`, nhưng hai module này được thiết kế với những ưu tiên rất khác nhau.

- `random` được tối ưu hoá cho hiệu năng cao trong mô hình hoá và mô phỏng, với khả năng sinh số giả ngẫu nhiên ở mức "đủ dùng".
- `secrets` được thiết kế để đảm bảo an toàn về mặt mật mã học cho các ứng dụng như băm mật khẩu, sinh token bảo mật và xác thực tài khoản.

Thông tin chi tiết về lý do việc bổ sung module `secrets` là cần thiết được trình bày trong [PEP 506][PEP506].

Module `secrets` tương đối nhỏ gọn và dễ hiểu, cung cấp các method để sinh số nguyên, bit, byte, token ngẫu nhiên hoặc chọn ngẫu nhiên một phần tử từ một dãy cho trước.

Để sử dụng `secrets`, trước tiên bạn phải `import` module này:

```python
>>> import secrets

# Returns n, where 0 <= n < 1000.
>>> secrets.randbelow(1000) 
577

# 32-bit integers.
>>> secrets.randbits(32) 
3028709440

>>> bin(secrets.randbits(32))
'0b11111000101100101111110011110100'

# Pick at random from a sequence.
>>> secrets.choice(['my', 'secret', 'thing']) 
'thing'

# Generate a token made up of random hexadecimal digits.
>>> secrets.token_hex() 
'f683d093ea9aa1f2607497c837cf11d7afaefa903c5805f94b64f068e2b9e621'

# Generate a URL-safe token of random alphanumeric characters.
>>> secrets.token_urlsafe(16) 
'gkSUKRdiPDHqmImPi2HMnw'
```

Nếu bạn đang viết các ứng dụng nhạy cảm về bảo mật, chắc chắn bạn sẽ muốn đọc [tài liệu đầy đủ][secrets], nơi cung cấp thêm lời khuyên và ví dụ.

[PEP506]: https://peps.python.org/pep-0506/
[pseudo-random-numbers]: https://www.khanacademy.org/computing/computer-science/cryptography/crypt/v/random-vs-pseudorandom-number-generators
[secrets]: https://docs.python.org/3/library/secrets.html
