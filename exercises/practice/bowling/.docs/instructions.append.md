# Hướng dẫn bổ sung

## Thông báo ngoại lệ

Đôi khi bạn cần [ném ra một ngoại lệ (*exception*)](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã của bạn dễ đọc hơn và hỗ trợ rất nhiều khi debug.
Với những tình huống bạn biết rõ kiểu lỗi, bạn có thể chọn ném ra một trong các [kiểu lỗi tích hợp sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo thông báo có ý nghĩa.

Bài tập này yêu cầu bạn dùng [câu lệnh raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" lỗi khi luật tính điểm hoặc luật chơi không được tuân thủ.
Các bài kiểm thử chỉ vượt qua nếu bạn vừa `raise` `exception` vừa kèm theo thông báo lỗi.

Để ném một `ValueError` kèm thông báo, hãy viết thông báo như một đối số (*argument*) cho kiểu `exception`:

```python
# example when a bonus is attempted with an open frame
raise IndexError("cannot throw bonus with an open tenth frame")

# example when fill balls are invalid
raise ValueError("invalid fill balls")
```
