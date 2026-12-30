# Hướng dẫn bổ sung

## Thông báo ngoại lệ

Đôi khi việc [raise một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions) (*exception*) là cần thiết.
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguồn gốc của lỗi.
Điều này giúp code của bạn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.
Trong những tình huống bạn biết nguồn gốc lỗi thuộc một loại nhất định, bạn có thể chọn raise một trong các [loại lỗi dựng sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn dùng [câu lệnh raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) (*statement*) để "ném" ra một `ValueError` khi đối số (*argument*) được truyền vào không phải là một giá trị nhị phân (*binary literal*) hợp lệ.
Các bài test sẽ chỉ pass nếu bạn vừa `raise` `exception` đó vừa kèm theo một thông báo.

Để raise một `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số cho kiểu `exception`:

```python
# example when the argument passed is not a valid binary literal
raise ValueError("Invalid binary literal: " + digits)
```
