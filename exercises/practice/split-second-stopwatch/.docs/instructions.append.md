# Bổ sung hướng dẫn

## Cách bài tập này được triển khai cho lộ trình Python

Các bài kiểm thử cho bài tập này kỳ vọng đồng hồ bấm giờ của bạn sẽ được triển khai trong một `class` Stopwatch.
Nếu bạn chưa quen với class trong Python, [concept:python/classes](), [classes][classes in python] (_từ tài liệu Python_), và [Python documentation tutorial][classes-tutorial] là những nơi phù hợp để bắt đầu.

Constructor của `Stopwatch` cần nhận một đối tượng có thể gọi `clock()` do bài kiểm thử cung cấp, vốn sẽ trả về thời gian hiện tại tính bằng giây.
Hàm `clock()` này có thể tiến lên mà không cần chờ đợi, và bạn có thể gọi nó bất cứ khi nào đồng hồ bấm giờ cần thời gian hiện tại.
Các giá trị đọc từ `clock()` có điểm bắt đầu tuỳ ý, vì vậy bạn nên tính thời gian đã trôi qua bằng hiệu giữa các lần đọc.

## Thuộc tính đối tượng (Object Properties) trong Python

Các bài kiểm thử sẽ gọi các thuộc tính (*property*) sau trên đối tượng Stopwatch của bạn:

- state
- current_lap
- previous_laps
- total

Thuộc tính đối tượng có thể được triển khai theo nhiều cách khác nhau.
Để biết một cách dễ dàng sử dụng decorator, hãy xem [`@property`][at-property].
Hãy kiểm tra kỹ các kiểu trả về dự kiến bằng cách xem lại các bài kiểm thử.

## Thông báo ngoại lệ

Đôi khi bạn cần [ném một ngoại lệ (*exception*)][raise-an-exception].
Khi làm điều này, bạn nên luôn bao gồm một **thông báo lỗi có ý nghĩa** để chỉ rõ nguồn gốc của lỗi.
Điều này giúp mã của bạn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.
Đối với những tình huống bạn biết nguồn lỗi thuộc một kiểu cụ thể, bạn có thể chọn raise một trong các [kiểu lỗi tích hợp sẵn][built-in-errors], nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn sử dụng [câu lệnh (*statement*) raise][raise-statement] để "ném" một `RuntimeError` nếu đồng hồ bấm giờ nhận một lệnh không tương thích với trạng thái hiện tại của nó.
Các bài kiểm thử chỉ vượt qua nếu bạn vừa `raise` một `exception` vừa kèm theo thông báo chính xác.
**Lưu ý**: Thông báo cần thiết sẽ khác nhau cho từng kịch bản, mặc dù cùng một _kiểu lỗi_ được ném ra.
Hãy kiểm tra kỹ các bài kiểm thử và khớp đúng thông báo.

Để ném một [`RuntimeError`][runtime-error] kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# if the operation is start, but the state is "running".
raise RuntimeError("cannot start an already running stopwatch")

# if the operation is stop, but the state is "stopped".
raise RuntimeError("cannot stop a stopwatch that is not running")
```

[built-in-errors]: https://docs.python.org/3/library/exceptions.html#base-classes
[classes-tutorial]: https://docs.python.org/3/tutorial/classes.html#tut-classes
[raise-statement]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
[raise-an-exception]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
[classes in python]: https://docs.python.org/3/tutorial/classes.html
[at-property]: https://docs.python.org/3/builtins/functions.html#property
[runtime-error]: https://docs.python.org/3/builtins/exceptions.html#RuntimeError
