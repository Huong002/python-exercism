<a id="instructions-append"></a>
# Hướng dẫn bổ sung

<a id="exception-messages"></a>
## Thông báo ngoại lệ

Đôi khi bạn cần [phát sinh một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ rất nhiều cho việc gỡ lỗi.
Trong những trường hợp biết rõ nguồn gốc lỗi thuộc một kiểu cụ thể, bạn có thể chọn phát sinh một trong các [kiểu lỗi dựng sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn dùng [câu lệnh raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để phát sinh `ValueError` nếu `matrix` không đều.
Các bài kiểm thử sẽ chỉ vượt qua khi bạn vừa `raise` đúng `exception` vừa kèm theo một thông báo lỗi.

Để phát sinh `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số cho kiểu `exception`:

```python
# if the matrix is irregular
raise ValueError("irregular matrix")
```
