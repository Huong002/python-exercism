# Hướng dẫn bổ sung

<a id="enum"></a>
## Enum

Bài tập này yêu cầu bạn sử dụng một [Enum][enum] để theo dõi trạng thái trò chơi.
Để tìm hiểu thêm về kiểu liệt kê (*enumeration*), hãy xem [Hướng dẫn cơ bản][basic-tutorial] trong tài liệu Python.

<a id="customizing-and-raising-exceptions"></a>
## Tùy chỉnh và ném ngoại lệ

Đôi khi bạn cần vừa [tùy chỉnh][customize] vừa [`raise`][raise-tutorial] ngoại lệ (*exception*) trong mã nguồn của mình.
Khi làm vậy, bạn luôn nên kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn của bạn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.

Các ngoại lệ tùy chỉnh có thể được tạo thông qua các lớp ngoại lệ mới (xem [`classes`][classes] để biết thêm chi tiết) thường là lớp con của [`Exception`][exception].

Với những tình huống mà bạn biết nguồn gốc lỗi là biến thể của một kiểu ngoại lệ cụ thể, bạn có thể chọn thừa kế (*inheritance*) từ một trong các [`built in error types`][builtin-exceptions] thuộc lớp _Exception_.
Khi ném lỗi, bạn vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn tạo một _ngoại lệ tùy chỉnh_ để được [raise][raise-statement]/"ném" khi trò chơi đã kết thúc nhưng người chơi vẫn cố gắng chơi tiếp.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn tùy chỉnh đúng các ngoại lệ, `raise` các ngoại lệ đó, và kèm theo thông báo lỗi phù hợp.
Hãy kiểm tra kỹ file kiểm thử để xem thông báo được mong đợi.

Để tùy chỉnh một `built-in exception`, hãy tạo một `class` thừa kế từ ngoại lệ đó.
Khi ném ngoại lệ tùy chỉnh kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# subclassing the built-in RuntimeError to create GameOverError
class GameOverError(RuntimeError):
    """Ngoại lệ được phát sinh khi bạn thử đoán nhưng trò chơi đã kết thúc.

    message: lời giải thích cho lỗi.

    """


# raising a GameOverError
raise GameOverError("You cannot guess after the game is over.")
```

[builtin-exceptions]: https://docs.python.org/3/library/exceptions.html#base-classes
[basic-tutorial]: https://docs.python.org/3/howto/enum.html#enum-basic-tutorial
[classes]: https://docs.python.org/3/tutorial/classes.html#tut-classes
[customize]: https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions
[enum]: https://docs.python.org/3/library/enum.html
[exception]: https://docs.python.org/3/library/exceptions.html#Exception
[raise-tutorial]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
[raise-statement]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
