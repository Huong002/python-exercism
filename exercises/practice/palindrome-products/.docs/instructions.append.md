# Hướng dẫn bổ sung

## Lưu ý về việc cài đặt `smallest` và `largest`:

Cả hai hàm phải nhận hai đối số (*argument*) theo từ khoá:
- `max_factor`: int
- `min_factor`: int, mặc định là 0

Giá trị trả về của chúng phải là một `tuple -- (value, factors)`, trong đó `value` chính là số đối xứng (palindrome) đó, và `factors` là một `iterable` chứa cả hai thừa số của số đối xứng theo thứ tự bất kỳ.


## Thông báo ngoại lệ

Đôi khi bạn cần phải [phát sinh một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions) (*exception*).
Khi làm vậy, bạn luôn nên kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn của bạn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.
Với những tình huống mà bạn biết trước nguồn lỗi thuộc một kiểu cụ thể, bạn có thể chọn phát sinh một trong các [kiểu lỗi có sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn sử dụng [câu lệnh `raise`](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) (*statement*) để "ném" ra một `ValueError` khi hàm `largest()` hoặc `smallest()` nhận một cặp thừa số không nằm trong khoảng hợp lệ.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn vừa `raise` phần `exception` vừa kèm theo một thông báo cho nó.

Để phát sinh một `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số cho kiểu `exception`:

```python
# if the max_factor is less than the min_factor
raise ValueError("min must be <= max")
```
