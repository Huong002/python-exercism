# Hướng dẫn bổ sung

## Thông báo ngoại lệ

Đôi khi bạn cần [phát sinh ngoại lệ][raise-an-exception] (*exception*).
Khi làm vậy, bạn luôn nên kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguồn gốc của lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ đáng kể cho việc debug.
Với những tình huống mà bạn biết trước nguồn lỗi thuộc một loại cụ thể, bạn có thể chọn phát sinh một trong các [kiểu lỗi tích hợp sẵn][built-in-errors], nhưng vẫn nên kèm theo thông báo có ý nghĩa.

Bài tập này yêu cầu bạn dùng [câu lệnh raise][raise-statement] để "ném" một `ValueError` nếu câu hỏi truyền vào `answer()` bị sai định dạng/không hợp lệ, hoặc chứa phép toán không xác định.
Các bài kiểm thử chỉ đạt nếu bạn vừa `raise` `exception` vừa kèm theo thông báo.
**Lưu ý**: Thông báo cần dùng khác nhau cho từng kịch bản, dù cùng phát sinh một _kiểu lỗi_.
Hãy kiểm tra kỹ các bài kiểm thử.

Để phát sinh một [`ValueError`][value-error] kèm thông báo, hãy truyền thông báo đó làm đối số (*argument*) cho kiểu `exception`:


```python
# if the question contains an unknown operation.
raise ValueError("unknown operation")

# if the question is malformed or invalid.
raise ValueError("syntax error")
```

Để _xử lý_ lỗi đã phát sinh trong một khối mã cụ thể, người ta có thể dùng [try-except][handling-exceptions].
Các khối `try-except` "bọc" đoạn mã có khả năng gây lỗi, ánh xạ tất cả ngoại lệ về một lỗi, nhiều lỗi, hoặc các đoạn mã khác để xử lý vấn đề:


```python
while len(equation) > 1:
        try:
           # The questionable/error-prone code goes here,in an indented block
           # It can contain statements, loops, if-else blocks, or other executable code.
           x_value, operation, y_value, *rest = equation
           ...
           ...

        except:
            # Code for what to do when an error gets thrown in the code above.
            # This could be one error, or more complicated logging, error checking and messaging.
            raise ValueError("syntax error")
```

[built-in-errors]: https://docs.python.org/3.11/library/exceptions.html#built-in-exceptions
[handling-exceptions]: https://docs.python.org/3.11/tutorial/errors.html#handling-exceptions
[raise-an-exception]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
[raise-statement]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
[value-error]: https://docs.python.org/3.11/library/exceptions.html#ValueError
