# Giới thiệu

[list][list] là một tập hợp khả biến (*mutable*) gồm các phần tử theo *thứ tự*.
Các `list` có thể chứa reference tới bất kỳ (hoặc nhiều) kiểu dữ liệu (*data type*) nào — bao gồm các `list` khác hoặc những cấu trúc dữ liệu như [tuples][tuples], [sets][sets], hay [dicts][dicts].
Bạn có thể duyệt qua nội dung bằng cấu trúc `for item in <list>`.
Nếu cần cả chỉ mục kèm theo nội dung, bạn có thể dùng `for index, item in enumerate(<list>)`.
Các phần tử bên trong một `list` có thể được truy cập thông qua `0-based index` tính từ bên trái, hoặc `-1-based index` tính từ bên phải.
Bạn có thể sao chép toàn bộ hoặc một phần của `list` bằng cú pháp *slice notation* hoặc `<list>.copy()`.
Python cung cấp nhiều [method][list-methods] hữu ích và tiện lợi để làm việc với `list`.

[dicts]: https://github.com/exercism/python/tree/main/concepts/dicts
[list-methods]: https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
[list]: https://docs.python.org/3/library/stdtypes.html#list
[sets]: https://github.com/exercism/python/tree/main/concepts/sets
[tuples]: https://github.com/exercism/python/tree/main/concepts/tuples
