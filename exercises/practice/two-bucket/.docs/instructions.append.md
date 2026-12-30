# Hướng dẫn bổ sung

## Thông báo ngoại lệ

Đôi khi bạn cần [ném ra một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguồn gốc của lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ đáng kể khi debug.
Trong những tình huống bạn biết trước nguồn gốc lỗi thuộc một kiểu cụ thể, bạn có thể chọn `raise` một trong các [kiểu lỗi tích hợp sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn sử dụng [câu lệnh `raise`](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném ra" một `ValueError`.
Các bài kiểm thử chỉ vượt qua nếu bạn vừa `raise` `exception` vừa kèm theo một thông báo với nó.

Để ném ra một `ValueError` kèm thông báo, hãy viết thông báo đó như một đối số (*argument*) cho kiểu `exception`:

```python
raise ValueError("A meaningful error message here.")
```
