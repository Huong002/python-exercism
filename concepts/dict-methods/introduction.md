# Các method của Dictionary trong Python

Lớp `dict` trong Python cung cấp nhiều [method][dict-methods] hữu ích, một số trong đó đã được giới thiệu trong bài tập concept về dictionary.

Concept này đề cập thêm một số method khác:

- `<dict>.setdefault()` tự động thêm khoá mà không ném ra KeyError.
- `<dict>.fromkeys(<iterable>, <default value>)` tạo một `dict` mới từ số lượng bất kỳ các đối tượng khả lặp (*iterable*).
- `<dict>.keys()`, `<dict>.values()`, và `<dict>.items()` cung cấp các iterator tiện lợi.
- `sorted(<dict>.items())` giúp dễ dàng sắp xếp lại các mục trong một `dict`.
- `<dict_one>.update(<dict_two>)` cập nhật một `dict` bằng các giá trị trùng lặp từ một `dict` khác.
- `<dict> | <other_dict>` và `<dict> |= <other_dict>` gộp hoặc cập nhật hai `dict` thông qua toán tử.
- `reversed(<dict>.keys())`, `reversed(<dict>.values())`, hoặc `reversed(<dict>.items())` tạo ra các góc nhìn _đảo ngược_.
- `<dict>.popitem()` xoá và trả về một cặp `key`, `value`.

[dict-methods]: https://docs.python.org/3/library/stdtypes.html#dict
