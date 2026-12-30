# Giới thiệu

Một generator trong Python là một _hàm có thể gọi_ hoặc biểu thức (*expression*) trả về một loại [iterator][iterator] đặc biệt gọi là [generator iterator][generator-iterator].
`Generator-iterators` có tính chất [lazy][lazy iterator]: chúng không lưu toàn bộ `values` trong bộ nhớ, mà _tạo ra_ giá trị khi cần.

Một hàm generator trông giống như mọi hàm thông thường khác, nhưng chứa một hoặc nhiều [biểu thức yield][yield expression].
Mỗi `yield` sẽ tạm dừng việc thực thi code và lưu lại trạng thái thực thi hiện tại (_bao gồm mọi biến cục bộ và câu lệnh try_).
Khi hàm generator tiếp tục chạy, nó khôi phục trạng thái ngay tại điểm tạm dừng — khác với hàm thông thường vốn đặt lại từ đầu mỗi lần gọi.

[lazy iterator]: https://en.wikipedia.org/wiki/Lazy_evaluation
[iterator]: https://docs.python.org/3.11/glossary.html#term-iterator
[yield expression]: https://docs.python.org/3.11/reference/expressions.html#yield-expressions
[generator-iterator]: https://docs.python.org/3.11/glossary.html#term-generator-iterator
