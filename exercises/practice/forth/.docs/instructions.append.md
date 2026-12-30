# Phụ lục hướng dẫn

## Tuỳ chỉnh và raise ngoại lệ

Đôi khi trong mã nguồn, bạn cần đồng thời [tuỳ chỉnh](https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions) và [`raise`](https://docs.python.org/3/tutorial/errors.html#raising-exceptions) các ngoại lệ (*exception*).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.

Bạn có thể tạo ngoại lệ tuỳ chỉnh thông qua các lớp ngoại lệ mới (xem [`classes`](https://docs.python.org/3/tutorial/classes.html#tut-classes) để biết thêm chi tiết) thường là lớp con của [`Exception`](https://docs.python.org/3/library/exceptions.html#Exception).

Trong những tình huống bạn biết rõ nguồn lỗi xuất phát từ một loại ngoại lệ cụ thể, bạn có thể chọn thừa kế (*inheritance*) từ một trong các [`built in error types`](https://docs.python.org/3/library/exceptions.html#base-classes) nằm dưới lớp _Exception_.
Khi raise lỗi, bạn vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn tạo một _ngoại lệ tuỳ chỉnh_ để được [raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement)/"ném ra" khi stack chưa đủ phần tử.
Các bài kiểm thử chỉ vượt qua nếu bạn tuỳ chỉnh đúng ngoại lệ phù hợp, `raise` ngoại lệ đó và kèm theo thông báo lỗi thích hợp.


```python
# subclassing the Exception to create a StackUnderflowError
class StackUnderflowError(Exception):
    """Ngoại lệ được phát sinh khi Stack không đầy.
       message: lời giải thích cho lỗi.
    """
    def __init__(self, message):
        self.message = message

        
# raising a StackUnderflowError
raise StackUnderflowError("Insufficient number of items in stack")
```

Ngoài ra, bài tập này còn yêu cầu bạn raise một số `built-in exceptions` kèm theo thông báo lỗi.
Để raise một `built-in exception` kèm thông báo, hãy viết thông báo đó như một đối số (*argument*) truyền vào kiểu `exception`:

```python
# an example when division by zero is attempted.
raise ZeroDivisionError("divide by zero")

#an example when the operation is undefined.
raise ValueError("undefined operation")
```
