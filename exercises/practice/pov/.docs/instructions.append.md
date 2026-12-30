<a id="instructions-append"></a>
# Bổ sung hướng dẫn

<a id="exception-messages"></a>
## Thông báo ngoại lệ

Đôi khi bạn cần [ném một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions) (*exception*).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ đáng kể việc debug.
Với những tình huống bạn biết trước nguyên nhân lỗi thuộc một kiểu cụ thể, bạn có thể chọn ném một trong các [kiểu lỗi tích hợp sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn dùng [câu lệnh raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) (*raise statement*) để ném nhiều `ValueErrors` nếu lớp `Tree()` nhận vào một cây không thể đổi hướng, hoặc không thể tìm thấy đường đi giữa một `start node` và một `end node`.
Các bài kiểm thử chỉ vượt qua nếu bạn vừa `raise` đúng kiểu `exception` mong đợi, vừa kèm theo đúng thông báo mong đợi.

Hãy kiểm tra kỹ các bài kiểm thử và kết quả mong đợi của chúng.
