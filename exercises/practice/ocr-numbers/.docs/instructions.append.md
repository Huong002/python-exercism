# Phần bổ sung hướng dẫn

## Thông báo ngoại lệ

Đôi khi bạn cần [ném một ngoại lệ (*exception*)](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.
Với những tình huống bạn đã biết nguyên nhân lỗi thuộc một kiểu cụ thể, bạn có thể chọn `raise` một trong các [kiểu lỗi có sẵn (*built-in error types*)](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo thông báo có ý nghĩa.

Bài tập này yêu cầu bạn dùng [câu lệnh `raise`](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" một `ValueError` khi hàm `convert()` nhận một chuỗi (*string*) không phải là số OCR hợp lệ.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn vừa `raise` đúng `exception` vừa kèm theo thông báo.

Để `raise` một `ValueError` kèm thông báo, hãy truyền thông báo làm đối số (*argument*) cho kiểu `exception`:

```python
# when the rows aren't multiples of 4
raise ValueError("Number of input lines is not a multiple of four")

# when the columns aren't multiples of 3
raise ValueError("Number of input columns is not a multiple of three")
```
