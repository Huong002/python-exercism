# Instructions append

## Thông báo ngoại lệ

Đôi khi bạn cần phải [phát sinh một ngoại lệ (*exception*)](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm điều này, bạn nên luôn bao gồm một **thông báo lỗi có ý nghĩa** để chỉ rõ nguồn gốc của lỗi là gì.
Điều này giúp mã nguồn của bạn dễ đọc hơn và hỗ trợ đáng kể cho việc debug.
Đối với những tình huống bạn biết rõ nguồn gốc lỗi thuộc một kiểu cụ thể, bạn có thể chọn phát sinh một trong các [kiểu lỗi có sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên bao gồm một thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn sử dụng [câu lệnh `raise`](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" `ValueErrors` nếu hàm khởi tạo `Queen` nhận vào các số âm, hoặc các số không phải là hàng hay cột hợp lệ.
Các bài test sẽ chỉ vượt qua nếu bạn vừa `raise` `exception` vừa kèm theo một thông báo.
Bạn cũng nên `raise` một `ValueError` nếu cả hai quân hậu được truyền vào phương thức `can_attack()` đều ở cùng một vị trí.

Để phát sinh một `ValueError` kèm thông báo, hãy viết thông báo đó như một đối số (*argument*) cho kiểu `exception`:

```python
# if the row parameter is negative
raise ValueError("row not positive")

# if the row parameter is not on the defined board
raise ValueError("row not on board")

# if the column parameter is negative
raise ValueError("column not positive")

# if the column parameter is not on the defined board
raise ValueError("column not on board")

# if both the queens are on the same location
raise ValueError("Invalid queen position: both queens in the same square")
```
