# Hướng dẫn bổ sung

## Tuỳ chỉnh và phát sinh ngoại lệ

Đôi khi bạn cần cả [tuỳ chỉnh](https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions) lẫn [`raise`](https://docs.python.org/3/tutorial/errors.html#raising-exceptions) các ngoại lệ (*exception*) trong code của mình.
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp code dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.

Bạn có thể tạo các ngoại lệ tuỳ chỉnh thông qua những lớp ngoại lệ mới (xem [`classes`](https://docs.python.org/3/tutorial/classes.html#tut-classes) để biết thêm chi tiết) thường kế thừa từ [`Exception`](https://docs.python.org/3/library/exceptions.html#Exception).

Trong những tình huống biết trước nguyên nhân lỗi sẽ là một dạng dẫn xuất từ một kiểu ngoại lệ nhất định, bạn có thể chọn kế thừa từ một trong các [`built in error types`](https://docs.python.org/3/library/exceptions.html#base-classes) thuộc lớp _Exception_.
Khi phát sinh lỗi, bạn vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn tạo hai _ngoại lệ tuỳ chỉnh_.
Một ngoại lệ được [phát sinh](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement)/"ném" khi bộ đệm vòng (*circular buffer*) của bạn đã **đầy**, và một ngoại lệ khi nó **trống**.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn tuỳ chỉnh đúng các ngoại lệ phù hợp, `raise` các ngoại lệ đó và kèm theo thông báo lỗi phù hợp.

Để tuỳ chỉnh một `built-in exception`, hãy tạo một `class` kế thừa từ ngoại lệ đó.
Khi phát sinh ngoại lệ tuỳ chỉnh kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# subclassing the built-in BufferError to create BufferFullException
class BufferFullException(BufferError):
    """Ngoại lệ được phát sinh khi CircularBuffer đã đầy.

    message: lời giải thích cho lỗi.

    """
    def __init__(self, message):
        self.message = message

        
# raising a BufferFullException
raise BufferFullException("Circular buffer is full")
```
