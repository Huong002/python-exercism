# Giới thiệu

Một `str` trong Python là một [dãy bất biến][text sequence] (*immutable sequence*) gồm các [điểm mã Unicode][unicode code points].
Chúng có thể bao gồm chữ cái, dấu thanh, ký tự định vị, chữ số, ký hiệu tiền tệ, emoji, dấu câu, nhiều loại khoảng trắng, ký tự xuống dòng và nhiều hơn nữa.

Chuỗi triển khai tất cả các [thao tác dãy phổ biến][common sequence operations] và có thể duyệt qua bằng cú pháp `for item in <str>` hoặc `for index, item in enumerate(<str>)`.
Chúng có thể được nối với nhau bằng `<str> + <other str>` hoặc `<str>.join(<iterable>)`, tách bằng `<str>.split(<separator>)`, và cung cấp nhiều tuỳ chọn định dạng cũng như ghép chuỗi.

Để làm việc sâu hơn với chuỗi, Python cung cấp một bộ phong phú các [string method][str-methods] giúp hỗ trợ tìm kiếm, làm sạch, biến đổi, dịch và nhiều thao tác khác.

Vì là _bất biến_ (*immutable*), giá trị của đối tượng `str` trong bộ nhớ không thay đổi; các method có vẻ như đang sửa đổi chuỗi thực chất trả về một bản sao hoặc thể hiện mới của đối tượng `str` đó.

[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[str-methods]: https://docs.python.org/3/library/stdtypes.html#string-methods
[text sequence]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[unicode code points]: https://stackoverflow.com/questions/27331819/whats-the-difference-between-a-character-a-code-point-a-glyph-and-a-grapheme
