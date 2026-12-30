# Giới thiệu

Trong Python, một [tuple][tuple] là một tập hợp _bất biến_ (*immutable*) gồm các phần tử xếp theo _dãy_ (_sequence_).
Giống như hầu hết các tập hợp khác, `tuples` có thể chứa bất kỳ (hoặc nhiều) kiểu dữ liệu nào -- bao gồm cả các `tuples` khác.
Tuple hỗ trợ tất cả các [thao tác dãy phổ biến (*common sequence operations*)][common sequence operations], nhưng **không** hỗ trợ [các thao tác dãy khả biến (*mutable sequence operations*)][mutable sequence operations].
Các phần tử của một tuple có thể được duyệt qua bằng cấu trúc `for item in <tuple>`.
Nếu bạn cần cả chỉ mục và giá trị của phần tử, bạn có thể dùng `for index, item in enumerate(<tuple>)`.
Giống như mọi dãy khác, các phần tử trong `tuples` có thể được truy cập bằng _ký hiệu ngoặc vuông_ (_bracket notation_) thông qua số `0-based index` tính từ bên trái hoặc số `-1-based index` tính từ bên phải.

[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[mutable sequence operations]: https://docs.python.org/3/library/stdtypes.html#mutable-sequence-types
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
