# Hướng dẫn bổ sung

## Thông báo ngoại lệ

Đôi khi bạn cần [kích hoạt một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions) (*exception*).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ ra nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ đáng kể khi debug.
Với những tình huống bạn biết rõ nguyên nhân lỗi thuộc một kiểu cụ thể, bạn có thể chọn `raise` một trong các [kiểu lỗi tích hợp sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn dùng [câu lệnh raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) (*statement*) để "ném" nhiều `ValueErrors` nếu hàm khởi tạo của lớp `PhoneNumber()` được truyền vào một số không phải là _số điện thoại hợp lệ_.
Điều này bao gồm các lỗi khi mã vùng hoặc mã tổng đài không hợp lệ, khi số có quá nhiều (hoặc quá ít) chữ số, và khi đầu vào chứa dấu câu hoặc chữ cái.
Các bài kiểm thử sẽ chỉ đạt nếu bạn vừa `raise` `exception` vừa kèm theo một thông báo lỗi.

Để `raise` một `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# if a phone number has less than 10 digits.
raise ValueError("must not be fewer than 10 digits")

# if a phone number has more than 11 digits.
raise ValueError("must not be greater than 11 digits")

# if a phone number has 11 digits, but starts with a number other than 1.
raise ValueError("11 digits must start with 1")

# if a phone number has an exchange code that starts with 0.
raise ValueError("exchange code cannot start with zero")

# if a phone number has an exchange code that starts with 1.
raise ValueError("exchange code cannot start with one")

# if a phone number has an area code that starts with 0.
raise ValueError("area code cannot start with zero")

# if a phone number has an area code that starts with 1.
raise ValueError("area code cannot start with one")

# if a phone number has punctuation in place of some digits.
raise ValueError("punctuations not permitted")

# if a phone number has letters in place of some digits.
raise ValueError("letters not permitted")
```