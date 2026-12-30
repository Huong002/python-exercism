# Hướng dẫn bổ sung

## Thông báo ngoại lệ

Đôi khi bạn cần [kích hoạt một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions) (*exception*).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ ra nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ đáng kể khi debug.
Với những tình huống bạn biết rõ nguyên nhân lỗi thuộc một kiểu cụ thể, bạn có thể chọn `raise` một trong các [kiểu lỗi tích hợp sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn dùng [câu lệnh raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) (*statement*) để "ném" một `ValueError` nếu hàm `classify()` được truyền vào một số không phải là _số nguyên dương_.
Các bài kiểm thử sẽ chỉ đạt nếu bạn vừa `raise` `exception` vừa kèm theo một thông báo lỗi.

Để `raise` một `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# if a number to be classified is less than 1.
raise ValueError("Classification is only possible for positive integers.")
```