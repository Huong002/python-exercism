# Hướng dẫn bổ sung

## Thông báo ngoại lệ

Đôi khi bạn cần [phát sinh một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm điều đó, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.
Trong những trường hợp bạn biết nguồn gốc lỗi thuộc một kiểu cụ thể, bạn có thể chọn phát sinh một trong các [kiểu lỗi tích hợp sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn dùng [câu lệnh raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" một `ValueError` nếu đầu vào thiếu dấu phân cách phù hợp, không viết hoa toàn bộ, không tạo thành cây có các nút (*nodes*), hoặc không tạo thành cây nào cả.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn vừa `raise` một `exception` vừa kèm theo thông báo lỗi cho nó.

Để phát sinh `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# if the tree properties as given do not have proper delimiters.
raise ValueError("properties without delimiter")

# if the tree properties as given are not all in uppercase.
raise ValueError("property must be in uppercase")

# if the input does not form a tree, or is empty.
raise ValueError("tree missing")

# if the input is a tree without any nodes.
raise ValueError("tree with no nodes")
```
