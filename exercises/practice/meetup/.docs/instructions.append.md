# Phần bổ sung hướng dẫn

## Cách bài tập này được tổ chức trong Python

Chúng ta đã thêm một mô tả tuần bổ sung (`fifth`) cho ngày trong tuần thứ năm của tháng, nếu có.
Nếu tháng đó không có ngày trong tuần thứ năm, bạn nên ném ra một ngoại lệ (*exception*).

## Tuỳ chỉnh và ném ngoại lệ

Đôi khi bạn cần vừa [tuỳ chỉnh](https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions) vừa [`raise`](https://docs.python.org/3/tutorial/errors.html#raising-exceptions) các ngoại lệ trong mã của mình.
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguồn gốc của lỗi.
Điều này giúp mã của bạn dễ đọc hơn và hỗ trợ đáng kể cho việc debug.

Các ngoại lệ tuỳ chỉnh có thể được tạo thông qua các lớp ngoại lệ mới (xem [`classes`](https://docs.python.org/3/tutorial/classes.html#tut-classes) để biết thêm chi tiết) thường là lớp con của [`Exception`](https://docs.python.org/3/library/exceptions.html#Exception).

Với những tình huống bạn biết nguồn lỗi xuất phát từ một kiểu ngoại lệ cụ thể, bạn có thể chọn thừa kế (*inheritance*) từ một trong các [`built in error types`](https://docs.python.org/3/library/exceptions.html#base-classes) bên dưới lớp _Exception_.
Khi ném lỗi, bạn vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn tạo một _ngoại lệ tuỳ chỉnh_ để được [ném](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement)/"thrown" khi hàm `meetup()` của bạn nhận vào sự kết hợp giữa tên thứ và số tuần không hợp lệ.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn tuỳ chỉnh đúng ngoại lệ, `raise` các ngoại lệ đó và kèm theo thông báo lỗi phù hợp.

Để tuỳ chỉnh một `built-in exception`, hãy tạo một `class` thừa kế từ ngoại lệ đó.
Khi ném ngoại lệ tuỳ chỉnh kèm thông báo, hãy truyền thông báo làm đối số (*argument*) cho kiểu `exception`:

```python
# subclassing the built-in ValueError to create MeetupDayException
class MeetupDayException(ValueError):
    """Ngoại lệ được phát sinh khi thứ trong tuần và số thứ tự của Meetup không tạo thành ngày hợp lệ.

    message: lời giải thích cho lỗi.

    """
    def __init__(self, message):
        self.message = message

        
# raising a MeetupDayException
raise MeetupDayException("That day does not exist.")
```
