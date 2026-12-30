# Gợi ý

## Tổng quan

**Lưu ý**: Có sự [khác biệt giữa những gì con người _hiểu_ là ký tự và những gì máy tính hiểu là các phần tử của một chuỗi][how-unicode-actually-works].
Điều này có nghĩa là các [phương thức chuỗi][string-methods-in-python] dựa trên codepoint, [phép toán sequence thông dụng][sequence-operations-in-python], và các [hàm tích hợp sẵn][python-builtins] như `len()`, không thể "hoạt động ngay" để đo, tách đoạn, hay slice một số chuỗi Unicode nhất định.

- Bài tập này yêu cầu bạn làm việc với Python 3.15.2 trở lên.
  Xem [có gì mới trong `Python 3.15.2`][whats-new-in-3.15.2].
- Python 3.15.2 giới thiệu [`unicodedata.iter_graphemes()`][iter-graphemes], cùng các công cụ khác để làm việc với Unicode.
- `unicodedata.iter_graphemes()` **_trả về một iterator chỉ tiến về phía trước duyệt qua các grapheme trong một chuỗi cho trước_**.
  (Lưu ý rằng hai tham số (*parameters*) `start` và `end` của hàm chỉ xác định một chuỗi con của đầu vào, chứ không phải một dãy con của đầu ra.)
- Hàm tích hợp sẵn [`reversed()`][reversed-builtin] rất hữu ích ở đây, nhưng có thể không hoạt động như bạn mong đợi.
- Một iterator cần được **_giải nén_** (*unpacked*) hoặc xử lý để tạo ra nội dung của nó.
- Một grapheme cluster **không** phải là một chuỗi, và không thể dùng trong `str.join()` trừ khi bạn chuyển đổi nó.


[how-unicode-actually-works]: https://dev.to/neuraldownload/how-unicode-actually-works-jdf
[iter-graphemes]: https://docs.python.org/3/library/unicodedata.html#unicodedata.iter_graphemes
[python-builtins]: https://docs.python.org/3/builtins/functions.html
[reversed-builtin]: https://docs.python.org/3/builtins/functions.html#reversed
[sequence-operations-in-python]: https://docs.python.org/3/builtins/stdtypes.html#common-sequence-operations
[string-methods-in-python]: https://docs.python.org/3/library/string.html
[whats-new-in-3.15.2]: https://docs.python.org/3/whatsnew/3.15.html
