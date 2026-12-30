# Phụ lục hướng dẫn

## Thông báo ngoại lệ

Đôi khi bạn cần phải [raise một ngoại lệ (*exception*)](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã của bạn dễ đọc hơn và hỗ trợ rất nhiều trong việc debug.
Với những tình huống bạn biết rõ nguồn gốc lỗi thuộc một kiểu cụ thể, bạn có thể chọn raise một trong các [kiểu lỗi có sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn sử dụng [câu lệnh (*statement*) raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để ném ra một `ValueError` nếu các tham số (*parameter*) series và/hoặc length truyền vào hàm `slice()` bị rỗng hoặc nằm ngoài phạm vi.
Các bài kiểm thử chỉ pass khi bạn vừa `raise` đúng `exception` vừa kèm theo thông báo cho nó.

Để raise một `ValueError` kèm thông báo, hãy viết thông báo đó như một đối số (*argument*) cho kiểu `exception`:

```python
# if the slice length is zero.
raise ValueError("slice length cannot be zero")

# if the slice length is negative.
raise ValueError("slice length cannot be negative")

# if the series provided is empty.
raise ValueError("series cannot be empty")

# if the slice length is longer than the series.
raise ValueError("slice length cannot be greater than series length")
```
