# Phụ lục hướng dẫn

## Thông báo ngoại lệ

Đôi khi bạn cần [ném ra một ngoại lệ (*exception*)](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ ra nguồn gốc của lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ rất nhiều khi debug.
Trong những tình huống bạn biết trước nguồn gốc lỗi thuộc một kiểu cụ thể, bạn có thể chọn ném ra một trong các [kiểu lỗi có sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn dùng [câu lệnh raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" một `ValueError` cho các cơ số đầu vào và đầu ra khác nhau.
Các bài test sẽ chỉ pass nếu bạn vừa `raise` một `exception` vừa kèm theo một thông báo có ý nghĩa.

Để ném ra `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# for input.
raise ValueError("input base must be >= 2")

# another example for input.
raise ValueError("all digits must satisfy 0 <= d < input base")

# or, for output.
raise ValueError("output base must be >= 2")
```
