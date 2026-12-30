# Phần bổ sung hướng dẫn

## Thông báo ngoại lệ

Đôi khi bạn cần phải [ném một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions) (*exception*).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ đáng kể cho việc debug.
Đối với những tình huống mà bạn biết nguồn gốc lỗi thuộc một kiểu nhất định, bạn có thể chọn `raise` một trong các [kiểu lỗi có sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn dùng [câu lệnh `raise`](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) (*statement*) để "ném" một `ValueError` nếu chuỗi cần giải mã hoặc mã hoá không đầy đủ.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn vừa `raise` `exception` đó vừa kèm theo một thông báo lỗi.

Để `raise` một `ValueError` kèm thông báo, hãy viết thông báo dưới dạng một đối số (*argument*) cho kiểu `exception`:

```python
# if the sequence is incomplete
raise ValueError("incomplete sequence")
```
