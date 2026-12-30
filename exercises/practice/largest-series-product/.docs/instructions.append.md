# Hướng dẫn bổ sung

## Thông báo ngoại lệ

Đôi khi bạn cần [ném ra một ngoại lệ (*exception*)](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn luôn nên kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn của bạn dễ đọc hơn và hỗ trợ rất nhiều khi debug.
Trong những trường hợp bạn biết trước nguyên nhân lỗi thuộc loại nào, bạn có thể chọn ném ra một trong các [kiểu lỗi có sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn sử dụng [câu lệnh (*statement*) raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" một `ValueError` khi hàm `largest_product()` của bạn nhận đầu vào không hợp lệ.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn vừa `raise` `exception` vừa kèm theo một thông báo.
Bạn cứ thoải mái tái sử dụng mã nguồn từ bài tập `series`!

Để ném một `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# span of numbers is longer than number series
raise ValueError("span must not exceed string length")

# span of number is negative
raise ValueError("span must not be negative")

# series includes non-number input
raise ValueError("digits input must only contain digits")
```
