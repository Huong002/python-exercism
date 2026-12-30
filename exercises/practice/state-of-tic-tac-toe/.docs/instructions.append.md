# Phụ lục hướng dẫn

## Thông báo ngoại lệ (*exception*)

Đôi khi bạn cần [phát sinh một ngoại lệ][raising-exceptions].
Khi làm vậy, bạn luôn nên kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.
Với những tình huống bạn biết trước nguyên nhân lỗi thuộc một kiểu cụ thể, bạn có thể chọn phát sinh một trong các [kiểu lỗi dựng sẵn][error-base-classes], nhưng vẫn nên kèm theo một thông báo có ý nghĩa.


Một ván `Tic Tac Toe` hợp lệ sẽ kết thúc khi một người chơi giành chiến thắng.
Nếu cả hai người chơi đều ở trạng thái thắng, bài tập này yêu cầu bạn dùng [câu lệnh raise][raise] và "ném" một `ValueError` trong lời giải.
Mã của bạn cũng phải ném một `ValueError` nếu một người chơi bị xác định là đi hai lượt liên tiếp, hoặc đi nước đầu tiên khi được phân công đi sau.


Để phát sinh một `ValueError` kèm thông báo, hãy truyền thông báo làm đối số (*argument*) cho kiểu `exception`:

```python
# Example when player O goes before player X.
raise ValueError("Wrong turn order: O started")

# Example when player X goes twice.
raise ValueError("Wrong turn order: X went twice")

# Example when player X wins AND player O wins.
raise ValueError("Impossible board: game should have ended after the game was won")
```

Bộ kiểm thử sẽ kiểm tra khớp chính xác thông báo lỗi, vì vậy hãy đọc kỹ kết quả mong đợi.

[raising-exceptions]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
[error-base-classes]: https://docs.python.org/3/library/exceptions.html#base-classes
[raise]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
