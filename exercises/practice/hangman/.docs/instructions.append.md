# Hướng dẫn bổ sung

## Hướng dẫn đặc biệt cho Python

Bài tập này **không yêu cầu** thư viện bên thứ ba.
Vui lòng bỏ qua các hướng dẫn liên quan đến **thư viện FRP**.


## Thông báo ngoại lệ

Đôi khi bạn cần [kích hoạt một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn luôn nên kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguồn gốc của lỗi.
Điều này giúp mã nguồn của bạn dễ đọc hơn và hỗ trợ đáng kể cho việc debug.
Trong những tình huống bạn biết rõ nguồn lỗi thuộc một kiểu nhất định, bạn có thể chọn kích hoạt một trong các [kiểu lỗi có sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn dùng [câu lệnh `raise`](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" một `ValueError` khi trò chơi đã kết thúc nhưng người chơi vẫn cố gắng tiếp tục chơi.
Bộ kiểm thử sẽ chỉ vượt qua nếu bạn vừa `raise` một `exception` vừa kèm theo thông báo cho nó.

Để kích hoạt một `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# when player tries to play, but the game is already over.
raise ValueError("The game has already ended.")
```
