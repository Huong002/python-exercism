# Gợi ý

## Tổng quan

- Tài liệu Python [Hướng dẫn về chuỗi][python-str-doc] cung cấp tổng quan về kiểu `str` trong Python.
- Các method chuỗi [`str.join()`][str-join] và [`str.split()`][str-split] rất hữu ích khi xử lý chuỗi.
- Tài liệu Python về [Kiểu dãy (*Sequence Types*)][common sequence operations] tóm tắt các thao tác chung cho mọi dãy, bao gồm `strings`, `lists`, `tuples`, và `ranges`.

Bài tập gồm bốn phần, mỗi phần cung cấp một tập văn bản hoặc từ ngữ để bạn xử lý.

## 1. Thêm tiền tố vào một từ

- Các chuỗi nhỏ có thể được nối với nhau bằng toán tử `+`.

## 2. Thêm tiền tố vào các nhóm từ

- Dù tin hay không, [`str.join()`][str-join] là tất cả những gì bạn cần ở đây.
**Không cần dùng vòng lặp**.
- Các bài kiểm thử sẽ truyền vào hàm của bạn một `list`.
Bạn không cần thay đổi `list` này nếu tìm được chuỗi phân tách phù hợp.
- Hãy nhớ rằng chuỗi phân tách nằm giữa các phần tử và "dán" chúng lại thành một chuỗi duy nhất.
Chuỗi phân tách được chèn _không kèm_ khoảng trắng, mặc dù bạn có thể đưa ký tự khoảng trắng vào bên trong nó.
- Giống như [`str.split()`][str-split], `str.join()` có thể xử lý chuỗi có độ dài tuỳ ý gồm bất kỳ mã Unicode nào.
_Khác với_ `str.split()`, nó còn có thể xử lý các đối tượng khả lặp (*iterable*) có độ dài tuỳ ý như `list`, `tuple`, và `set`.

## 3. Xoá hậu tố khỏi một từ

- Chuỗi có thể được đánh chỉ số hoặc lấy `slice` từ bên trái (bắt đầu từ 0) hoặc từ bên phải (bắt đầu từ -1).
- Nếu bạn muốn lấy mã ký tự cuối cùng của một chuỗi có độ dài tuỳ ý, bạn có thể dùng `[-1]`.
- Ba chữ cái cuối cùng trong chuỗi có thể được tách ra bằng chỉ số âm.
Ví dụ: `beautiful'[:-3] == 'beauti`.

## 4. Trích xuất và chuyển đổi một từ

- Dùng [`str.split()`][str-split] sẽ trả về một `list` các chuỗi được tách theo khoảng trắng.
- `lists` là kiểu dãy và có thể đánh chỉ số.
- [`str.split()`][str-split] có thể được đánh chỉ số trực tiếp: `'Exercism rocks!'.split()[0] == 'Exercism'`.
- Hãy cẩn thận với dấu câu!
Dấu chấm có thể được xoá bằng `slice`: `'dark.'[:-1] == 'dark'`.


[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[python-str-doc]: https://docs.python.org/3/tutorial/introduction.html#strings
[str-join]: https://docs.python.org/3/library/stdtypes.html#str.join
[str-split]: https://docs.python.org/3/library/stdtypes.html#str.split
