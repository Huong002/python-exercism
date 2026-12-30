# Gợi ý

## Tổng quát

**Ghi nhớ**: Có một [sự khác biệt giữa những gì người đọc _hiểu_ là 5 ký tự và những gì máy tính hiểu là các phần tử của một chuỗi][how-unicode-actually-works].
Điều này có nghĩa là các [phương thức chuỗi][string-methods-in-python] dựa trên codepoint, các [phép toán sequence phổ biến][sequence-operations-in-python], và các [hàm tích hợp sẵn][python-builtins] như `len()`, không "hoạt động trơn tru" để đo, phân đoạn, hoặc slice một số chuỗi Unicode nhất định.

- Bài tập này yêu cầu bạn làm việc với Python 3.15.2 trở lên.
  Xem [có gì mới trong `Python 3.15.2`][whats-new-in-3.15.2].
- Python 3.15.2 giới thiệu [`unicodedata.iter_graphemes()`][iter-graphemes], cùng nhiều công cụ khác để làm việc với Unicode.
- `unicodedata.iter_graphemes()` **_trả về một iterator duyệt qua các grapheme trong một chuỗi cho trước_**.
  (Lưu ý rằng các tham số (*parameter*) `start` và `end` của hàm chỉ xác định chuỗi con của đầu vào, không phải dãy con của đầu ra.)
- Một iterator cần được **_unpacking_** hoặc xử lý để trả về nội dung của nó.
- Một grapheme cluster **không** phải là một chuỗi, và không thể dùng trong `str.join()`, trừ khi bạn chuyển đổi nó.


[whats-new-in-3.15.2]: https://docs.python.org/3/whatsnew/3.15.html
[how-unicode-actually-works]: https://dev.to/neuraldownload/how-unicode-actually-works-jdf
[string-methods-in-python]: https://docs.python.org/3/library/string.html
[python-builtins]: https://docs.python.org/3/builtins/functions.html
[sequence-operations-in-python]: https://docs.python.org/3/builtins/stdtypes.html#common-sequence-operations
[iter-graphemes]: https://docs.python.org/3/library/unicodedata.html#unicodedata.iter_graphemes
