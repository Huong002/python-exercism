# Hướng dẫn bổ sung

## Cấu trúc bài tập này trong Python

Mặc dù danh sách liên kết (*linked list*) có thể được triển khai theo nhiều cách với nhiều cấu trúc dữ liệu nền tảng khác nhau, ở đây chúng tôi yêu cầu bạn triển khai danh sách liên kết theo hướng đối tượng (OOP).

Trong file mẫu, bạn sẽ thấy phần khởi đầu của lớp `Node`, cũng như lớp `LinkedList`.
Lớp `Node` của bạn cần theo dõi giá trị của nó, cũng như các nút đứng trước và đứng sau.
Các method `push`, `pop`, `shift`, `unshift` và phương thức đặc biệt cho `len` cần được triển khai trong lớp `LinkedList`.
Bạn cũng có thể thấy hữu ích khi triển khai một method đặc biệt `iter` để duyệt lặp.

Khác với bài tập cốt lõi, chúng ta sẽ kiểm thử các điều kiện lỗi bằng cách gọi `pop` và `shift` trên các `LinkedLists` rỗng, vì vậy bạn sẽ cần dùng `raise` để ném lỗi một cách phù hợp.

Cuối cùng, chúng tôi muốn bạn triển khai `delete` ngoài các method đã nêu ở trên.
`delete` sẽ nhận một đối số (*argument*), đó là giá trị cần xoá khỏi danh sách liên kết.
Nếu giá trị xuất hiện nhiều hơn một lần, chỉ **lần xuất hiện đầu tiên** nên được xoá.

<br>

## Thông báo ngoại lệ

Đôi khi bạn cần [ném một ngoại lệ][raising] (*exception*).
Khi làm vậy, bạn nên luôn bao gồm một **thông báo lỗi có ý nghĩa** để chỉ ra nguồn gốc của lỗi.
Điều này làm cho mã của bạn dễ đọc hơn và hỗ trợ đáng kể việc debug.
Đối với những tình huống bạn biết nguồn lỗi sẽ thuộc một loại nhất định, bạn có thể chọn ném một trong các [kiểu lỗi tích hợp sẵn][error types], nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn sử dụng [câu lệnh `raise`][raise] để "ném" một `ValueError` khi giá trị nút đang được `delete()` không tìm thấy trong danh sách liên kết.
Ngoài ra, một `IndexError` nên được ném nếu không còn nút nào để `pop()`.
Các kiểm thử sẽ chỉ đạt nếu bạn vừa `raise` các `exceptions` này vừa bao gồm thông báo đi kèm với chúng.

Để ném một `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số cho kiểu `exception`:

```python
# When the value passed to `delete()` is not found.
if not found:
    raise ValueError("Value not found")

```

Để ném một `IndexError` kèm thông báo, hãy viết thông báo đó làm đối số cho kiểu `exception`:

```python
# When pop() is called and there are no nodes left in the linked list
if self.length == 0:
    raise IndexError("List is empty")

```


## Các method đặc biệt trong Python

Các kiểm thử cho bài tập này cũng sẽ gọi `len()` trên `LinkedList` của bạn.
Để `len()` hoạt động, bạn sẽ cần tạo một method đặc biệt `__len__`.
Để biết chi tiết về cách triển khai các method đặc biệt hay "dunder" trong Python, hãy xem [Tài liệu Python: Basic Object Customization][basic customization] và [Tài liệu Python: object.__len__(self)][__len__].

Chúng tôi cũng khuyến nghị tạo một method đặc biệt [`__iter__`][__iter__] để giúp duyệt qua danh sách liên kết của bạn.

<br>

[__iter__]: https://docs.python.org/3/reference/datamodel.html#object.__iter__
[__len__]: https://docs.python.org/3/reference/datamodel.html#object.__len__
[basic customization]: https://docs.python.org/3/reference/datamodel.html#basic-customization
[error types]: https://docs.python.org/3/library/exceptions.html#base-classes
[raise]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
[raising]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
