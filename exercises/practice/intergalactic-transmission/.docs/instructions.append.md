# Phụ lục hướng dẫn

## Làm việc với `bytes`

Cả `transmit_sequence(message)` và `decode_message(message)` đều phải nhận một [đối tượng `bytes`][bytes] của Python và trả về một đối tượng `bytes`.
Một đối tượng `bytes` là một dãy bất biến (*immutable*) gồm các số nguyên từ `0` đến `255` — việc indexing hoặc lặp qua nó sẽ tạo ra _các giá trị byte nguyên_.
Các bài kiểm thử sử dụng [`bytes.fromhex()`][bytes-fromhex] để tạo đối tượng `byte` từ ký hiệu hệ thập lục phân.

Ví dụ, thông điệp trong phần hướng dẫn có thể được tạo và truyền đi như sau:

```python
>>> message = bytes([0xC0, 0x01, 0xC0, 0xDE])
>>> transmit_sequence(message) == bytes([0xC0, 0x00, 0x71, 0x1B, 0xE1])
True
```

## Thông báo ngoại lệ

Đôi khi chúng ta cần [phát sinh một ngoại lệ][raise-an-exception].
Khi làm vậy, hãy đảm bảo đính kèm một thông báo lỗi có ý nghĩa để chỉ rõ nguồn gốc của vấn đề.

Bài tập này yêu cầu `decode_message()` phát sinh ngoại lệ (*exception*) [`ValueError`][value-error] với thông báo `"wrong parity"` nếu bất kỳ byte nào nhận được có số lượng bit `1` lẻ.
Các bài kiểm thử kiểm tra cả loại ngoại lệ lẫn thông báo chính xác.

Hãy dùng [câu lệnh `raise`][raise-statement] với thông báo lỗi làm đối số (*argument*):

```python
# A received byte such as 0x07 has three 1 bits, so its parity is wrong.
raise ValueError("wrong parity")
```

[bytes]: https://docs.python.org/3/library/stdtypes.html#bytes
[bytes-fromhex]: https://docs.python.org/3/library/stdtypes.html#bytes.fromhex
[raise-an-exception]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
[raise-statement]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
[value-error]: https://docs.python.org/3/library/exceptions.html#ValueError
