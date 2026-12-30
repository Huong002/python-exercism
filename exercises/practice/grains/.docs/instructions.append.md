# Hướng dẫn bổ sung

## Thông báo ngoại lệ

Đôi khi bạn cần [ném ra một ngoại lệ (*exception*)](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn của bạn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.
Với những tình huống mà bạn biết trước nguyên nhân lỗi thuộc một kiểu nhất định, bạn có thể chọn ném ra một trong các [kiểu lỗi tích hợp sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn dùng [câu lệnh (*statement*) raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" ra một `ValueError` khi giá trị ô cờ đầu vào nằm ngoài phạm vi hợp lệ.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn vừa `raise` ngoại lệ `exception` vừa kèm theo một thông báo cho nó.

Để ném ra một `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# when the square value is not in the acceptable range        
raise ValueError("square must be between 1 and 64")
```
