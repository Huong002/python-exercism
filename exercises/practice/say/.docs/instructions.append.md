# Hướng dẫn bổ sung

<a id="exception-messages"></a>
## Thông báo ngoại lệ

Đôi khi bạn cần [ném một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn luôn nên kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn của bạn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.
Với những tình huống mà bạn biết nguồn gốc lỗi thuộc một loại cụ thể, bạn có thể chọn `raise` một trong các [kiểu lỗi tích hợp sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn sử dụng [câu lệnh raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" một `ValueError` nếu số đầu vào cho `say()` nằm ngoài phạm vi.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn vừa `raise` `exception` vừa kèm theo một thông báo lỗi.

Để `raise` một `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# if the number is negative
raise ValueError("input out of range")

# if the number is larger than 999,999,999,999
raise ValueError("input out of range")
```
