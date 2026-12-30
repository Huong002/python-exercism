# Phụ lục hướng dẫn

## Mô tả về DSL

Một đồ thị trong DSL này là một đối tượng có kiểu `Graph`.
Đối tượng này nhận vào một `list` gồm một hoặc nhiều tuple mô tả:

- các thuộc tính (attributes)
- các `Nodes`
- các `Edges`

Phần triển khai của `Node` và `Edge` đã được cung cấp sẵn trong `dot_dsl.py`.

Để biết thêm chi tiết về thiết kế mong đợi của DSL cũng như các kiểu lỗi và thông báo lỗi cần có, hãy xem các trường hợp kiểm thử trong `dot_dsl_test.py`.

## Thông báo ngoại lệ

Đôi khi bạn cần [ném một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã của bạn dễ đọc hơn và hỗ trợ đáng kể cho việc debug.
Trong những trường hợp bạn biết trước kiểu lỗi nguồn, bạn có thể chọn `raise` một trong các [kiểu lỗi dựng sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn dùng [câu lệnh `raise`](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để ném `TypeError` khi `Graph` không đúng định dạng, và `ValueError` khi `Edge`, `Node`, hoặc `attribute` không đúng định dạng.
Các bài kiểm thử chỉ vượt qua khi bạn vừa `raise` `exception` vừa kèm theo một thông báo cho nó.

Để `raise` một lỗi kèm thông báo, hãy truyền thông báo làm đối số (*argument*) cho kiểu `exception`:

```python
# Graph is malformed
raise TypeError("Graph data malformed")

# Edge has incorrect values
raise ValueError("EDGE malformed")
```
