# Hướng dẫn bổ sung

## Cách bài tập này được cài đặt cho nhánh Python

Các bài kiểm thử của bài tập này kỳ vọng đồng hồ của bạn được cài đặt trong một `class` Clock.
Nếu bạn chưa quen với lớp (*class*) trong Python, [concept:python/classes]() và [classes][classes in python] (_từ tài liệu Python_) là những nơi rất tốt để bắt đầu.

## Biểu diễn class của bạn

Khi làm việc và debug các [đối tượng (*object*)][what-is-an-object], việc có một cách biểu diễn rõ ràng cho đối tượng đó rất quan trọng.
Ví dụ — nếu bạn tạo một đối tượng [`datetime.datetime`][datetime] mới trong môi trường [REPL][REPL] của Python, bạn có thể xem [biểu diễn chuỗi][str-rep-classes] của nó:

```python
>>> from datetime import datetime
>>> new_date = datetime(2022, 5, 4)
>>> new_date
datetime.datetime(2022, 5, 4, 0, 0)
```

`class` Clock của bạn cần tạo ra một `object` tuỳ chỉnh để xử lý thời gian _không kèm_ ngày.
Một khía cạnh quan trọng của `class` này là cách nó được biểu diễn dưới dạng _chuỗi_.
Các lập trình viên khác khi sử dụng hoặc gọi các `objects` Clock tạo từ `class` Clock sẽ dựa vào biểu diễn chuỗi này để debug và thực hiện những công việc khác.
Tuy nhiên, biểu diễn mặc định trên một `class` tuỳ chỉnh lại không hữu ích lắm:

```python
>>> Clock(12, 34)
<Clock object st 0x102807b20 >
```

Để tạo biểu diễn hữu ích hơn, bạn có thể định nghĩa một [phương thức đặc biệt][dunder-methods] [`__repr__`][repr-method] trên `class`.

Lý tưởng nhất, method `__repr__` trả về code Python hợp lệ có thể dùng để tái tạo lại đối tượng khi truyền vào [`eval()`][eval-built-in] — đúng như nêu trong [đặc tả cho method `__repr__`][repr-docs].
Việc trả về code Python hợp lệ cho phép lập trình viên khác sao chép và dán trực tiếp `str` đó vào code hoặc REPL.
Một `Clock` biểu diễn 11:30 AM có thể trông như sau:

```python
 `Clock(11, 30)`
```

Định nghĩa method `__repr__` là một thực hành tốt cho mọi class tuỳ chỉnh.
Một vài điều khác cần cân nhắc:

- Thông tin trả về từ method này nên hữu ích khi debug sự cố.
- _Lý tưởng nhất_, method này trả về một chuỗi là code Python hợp lệ — dù không phải lúc nào cũng khả thi.
- Nếu code Python hợp lệ không thực tế, quy ước là trả về một đoạn mô tả nằm giữa dấu ngoặc nhọn: `< ...a practical description... >`.

### Chuyển đổi chuỗi

Ngoài method `__repr__`, có thể bạn cũng cần một biểu diễn chuỗi thay thế "dễ đọc với con người" cho `class`.
Biểu diễn này có thể được dùng để định dạng đối tượng cho đầu ra chương trình hoặc tài liệu.
Bạn thực hiện việc này bằng cách viết method đặc biệt [`__str__`][str-dunder].
Hãy xem lại `datetime.datetime`:

```python
>>> str(datetime.datetime(2022, 5, 4))
'2022-05-04 00:00:00'
```

Khi một đối tượng `datetime` được yêu cầu chuyển đổi sang biểu diễn chuỗi, nó trả về một `str` được định dạng theo [tiêu chuẩn ISO 8601][ISO 8601], có thể được hầu hết thư viện ngày giờ phân tích thành ngày và giờ dễ đọc với con người.

Trong bài tập này, bạn sẽ có cơ hội viết method `__str__` cho Clock của mình, bên cạnh method `__repr__`.

```python
>>> str(Clock(11, 30))
'11:30'
```

Để hỗ trợ việc chuyển đổi chuỗi này, bạn cần tạo một method đặc biệt `__str__` trên `class` của mình trả về chuỗi "dễ đọc với con người" hơn, hiển thị giờ của Clock.

Nếu bạn không tạo method `__str__` mà gọi `str()` trên class của mình, Python sẽ thử gọi `__repr__` làm phương án dự phòng.
Vì vậy, nếu bạn chỉ cài đặt một trong hai method đặc biệt này, tốt hơn hết hãy tạo `__repr__` thay vì chỉ tạo `__str__`.

[ISO 8601]: https://www.iso.org/iso-8601-date-and-time-format.html
[REPL]: https://pythonprogramminglanguage.com/repl/
[classes in python]: https://docs.python.org/3/tutorial/classes.html
[datetime]: https://docs.python.org/3/library/datetime.html#available-types
[dunder-methods]: https://www.pythonmorsels.com/every-dunder-method/
[eval-built-in]: https://docs.python.org/3/library/functions.html#eval
[repr-docs]: https://docs.python.org/3/reference/datamodel.html#object.__repr__
[repr-method]: https://docs.python.org/3/library/functions.html#repr
[str-dunder]: https://docs.python.org/3/reference/datamodel.html#object.__str__
[str-rep-classes]: https://www.digitalocean.com/community/tutorials/python-str-repr-functions#introduction
[what-is-an-object]: https://realpython.com/ref/glossary/object/
