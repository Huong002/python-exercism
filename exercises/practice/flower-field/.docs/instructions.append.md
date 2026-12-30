<a id="instructions-append"></a>
# Hướng dẫn bổ sung

<a id="exception-messages"></a>
## Thông báo ngoại lệ

Đôi khi bạn cần [ném một ngoại lệ (*exception*)](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn luôn nên kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ đáng kể cho việc debug.
Đối với những tình huống mà bạn biết trước nguồn lỗi thuộc một kiểu nhất định, bạn có thể chọn `raise` một trong các [kiểu lỗi tích hợp sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn dùng [câu lệnh (*statement*) `raise`](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" một `ValueError` khi hàm `board()` nhận đầu vào không hợp lệ.
Các bài test sẽ chỉ pass nếu bạn vừa `raise` đúng `exception` vừa kèm theo một thông báo.

Để `raise` một `ValueError` kèm thông báo, hãy truyền thông báo làm đối số (*argument*) cho kiểu `exception`:

```python
# when the board receives malformed input
raise ValueError("The board is invalid with current input.")
```
