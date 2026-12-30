# Hướng dẫn bổ sung

## Thông báo ngoại lệ

Đôi khi bạn cần [phát sinh một ngoại lệ (*exception*)](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguồn gốc của lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.
Trong những tình huống bạn biết nguồn gốc lỗi thuộc một loại cụ thể, bạn có thể chọn phát sinh một trong các [kiểu lỗi tích hợp sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo thông báo có ý nghĩa.

Giả thuyết Collatz chỉ xét các **số nguyên dương nghiêm ngặt**, nên bài tập này yêu cầu bạn dùng [câu lệnh `raise`](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) và "ném" một `ValueError` trong lời giải nếu giá trị đầu vào bằng 0 hoặc là số nguyên âm.
Các bài kiểm thử chỉ đạt khi bạn vừa `raise` `exception` vừa đính kèm thông báo cho nó.

Để phát sinh `ValueError` kèm thông báo, hãy viết thông báo như một đối số (*argument*) cho kiểu `exception`:

```python
# example when argument is zero or a negative integer
raise ValueError("Only positive integers are allowed")
```
