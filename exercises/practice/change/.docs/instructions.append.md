# Hướng dẫn bổ sung

## Thông báo ngoại lệ

Đôi khi bạn cần [phát sinh một ngoại lệ (*exception*)](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp code dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.
Trong những tình huống biết trước nguyên nhân lỗi thuộc một kiểu nhất định, bạn có thể chọn phát sinh một trong các [kiểu lỗi có sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn dùng [câu lệnh (*statement*) raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" một `ValueError` khi không thể trả tiền thừa bằng các đồng xu được cung cấp.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn vừa `raise` một `exception` vừa kèm theo thông báo lỗi.

Để phát sinh `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# example when change cannot be made with the coins passed in
raise ValueError("can't make target with given coins")
```
