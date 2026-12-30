# Hướng dẫn bổ sung

## Cách bài tập này được cấu trúc cho nhánh Python

Các bài kiểm thử cho bài tập này kỳ vọng lời giải của bạn được triển khai dưới dạng một `class` RelativeDistance trong Python.
Nếu bạn chưa quen với `class` trong Python, [concept:python/classes]() và [`classes` trong tài liệu Python chính thức][classes in python] là những nơi phù hợp để bắt đầu.


`RelativeDistance` cần được khởi tạo (_xem [`__init__()`][init] để biết thêm thông tin_) bằng `family_tree`, một từ điển trong đó các `keys` là cá nhân và `values` là các `list` chứa con của cá nhân đó.
Bạn cũng sẽ cần triển khai một [method][methods] tên là `degree_of_separation` để trả về bậc quan hệ (*degree of separation*) giữa `person_a` và `person_b`, là các cá nhân trong cây phả hệ được truyền vào.


Bạn được cung cấp một bản triển khai khung cho [special method][special-methods] `__init__` dùng để tạo thể hiện của lớp `RelativeDistance`, cũng như phần khung của method `degree_of_separation`.
Đầu tiên, bạn cần tuỳ chỉnh `__init__` với một attribute phù hợp trên `self` (_thể hiện_) để biểu diễn dữ liệu `family_tree`.
Sau đó bạn có thể thêm logic vào method `degree_of_separation` để tính bậc quan hệ giữa `person_a` và `person_b`.


## Thông báo ngoại lệ (*exception*)

Đôi khi bạn cần [kích hoạt một ngoại lệ][raising-exceptions].
Khi làm điều này, bạn luôn nên kèm theo một **thông báo lỗi có ý nghĩa** để chỉ ra nguồn gốc của lỗi.
Điều này giúp mã nguồn của bạn dễ đọc hơn và hỗ trợ đáng kể cho việc debug.
Đối với các tình huống bạn biết nguồn lỗi sẽ thuộc một kiểu nhất định, bạn có thể chọn `raise` một trong các [kiểu lỗi dựng sẵn][base-error-classes], nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn sử dụng [câu lệnh `raise`][raise-statement] để "ném" nhiều `ValueError`.
Trong kịch bản đầu tiên, bạn sẽ cần `raise` một `ValueError` khi một trong hai hoặc cả hai người được truyền vào method `RelativeDistance.degree_of_separation` không có mặt trong cây phả hệ.

```python
# Example when Person A is not in the tree.
raise ValueError("Person A not in family tree.")
```

Nếu cả hai người đều có mặt trong cây phả hệ, bạn sẽ cần `raise` một `ValueError` khi không có kết nối hợp lệ nào giữa họ theo các quy tắc đã định.

```python
# Example when there are no valid connections.
raise ValueError("No connection between person A and person B.")
```

Các bài kiểm thử sẽ chỉ vượt qua nếu bạn vừa `raise` đúng kiểu `exception` kỳ vọng vừa kèm theo thông báo đúng kỳ vọng.
Vui lòng kiểm tra kỹ các bài kiểm thử và kết quả kỳ vọng của chúng, vì những hướng dẫn này chưa bao quát hết mọi trường hợp.

[base-error-classes]: https://docs.python.org/3/library/exceptions.html#base-classes
[classes in python]: https://docs.python.org/3/tutorial/classes.html
[init]: https://docs.python.org/3/reference/datamodel.html#object.__init__
[methods]: https://docs.python.org/3/tutorial/classes.html#class-definition-syntax
[raising-exceptions]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
[raise-statement]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
[special-methods]: https://docs.python.org/3.11/reference/datamodel.html#special-method-names
