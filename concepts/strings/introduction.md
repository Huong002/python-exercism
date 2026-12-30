# Giới thiệu

Trong Python, một `str` là một [dãy bất biến (*immutable sequence*)][text sequence] gồm các [Unicode code point][unicode code points].
Chúng có thể bao gồm chữ cái, dấu phụ, ký tự định vị, chữ số, ký hiệu tiền tệ, emoji, dấu câu, khoảng trắng, ký tự xuống dòng và nhiều loại khác.

Chuỗi hỗ trợ tất cả các [thao tác dãy phổ biến (*common sequence operations*)][common sequence operations] và có thể được duyệt qua bằng cú pháp `for item in <string>` hoặc `for index, item in enumerate(<string>)`.

Chuỗi có thể được nối với nhau bằng `<str> + <other str>` hoặc `<str>.join(<iterable>)` và tách ra thông qua `<str>.split(<separator>)`.
Chúng cũng cung cấp nhiều tuỳ chọn định dạng, ghép nối và tạo mẫu khác.

Vì là bất biến, giá trị của một đối tượng `str` trong bộ nhớ không thay đổi; các phương thức trông có vẻ chỉnh sửa chuỗi thực chất trả về một bản sao hoặc thể hiện mới của `str`.

Để tìm hiểu sâu hơn về thông tin mà một chuỗi mã hoá (hay _"làm thế nào máy tính biết cách dịch các số không và số một thành chữ cái?"_), [bài blog này luôn rất hữu ích][joel-on-text].
Tài liệu Python cũng cung cấp một bài hướng dẫn rất chi tiết về [Unicode HOWTO][unicode how-to], thảo luận về việc Python hỗ trợ đặc tả Unicode trong các module `str`, `bytes` và `re`, các lưu ý về locale, cũng như một số vấn đề thường gặp khi mã hoá và dịch thuật.


[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[joel-on-text]: https://www.joelonsoftware.com/2003/10/08/the-absolute-minimum-every-software-developer-absolutely-positively-must-know-about-unicode-and-character-sets-no-excuses/
[text sequence]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[unicode code points]: https://stackoverflow.com/questions/27331819/whats-the-difference-between-a-character-a-code-point-a-glyph-and-a-grapheme
[unicode how-to]: https://docs.python.org/3/howto/unicode.html
