# Sets

Một [`set`][type-set] là một tập hợp _khả biến_ (*mutable*) và _không có thứ tự_ gồm các đối tượng [_hashable_][hashable].
Các phần tử của `set` phải phân biệt — không cho phép phần tử trùng lặp.
Chúng có thể chứa nhiều kiểu dữ liệu khác nhau và thậm chí cả các cấu trúc lồng nhau như `tuple` chứa các `tuples` — miễn là mọi phần tử đều có thể được _băm_ (*hashed*).
`set` cũng có phiên bản bất biến (*immutable*) là [`frozenset`][type-frozenset].

`set` thường được dùng nhất để loại bỏ nhanh các phần tử trùng lặp khỏi những cấu trúc dữ liệu hoặc nhóm phần tử khác.
Chúng cũng được dùng để so sánh hiệu quả khi không cần giữ thứ tự hay theo dõi phần tử trùng lặp.

Giống như các kiểu tập hợp khác (_dictionary, list, tuple_), `sets` hỗ trợ:
- Duyệt phần tử qua `for item in <set>`,
- Kiểm tra phần tử thuộc tập qua `in` và `not in`,
- Tính độ dài thông qua `len()`, và
- Tạo bản sao nông (*shallow copy*) thông qua `copy()`.

`sets` không hỗ trợ:
- Đánh chỉ số (`indexing`) dưới bất kỳ hình thức nào
- Sắp xếp theo thứ tự hoặc theo thứ tự chèn
- Cắt đoạn (`slicing`)
- Nối chuỗi bằng `+`


Việc kiểm tra phần tử thuộc một `set` có độ phức tạp thời gian hằng số (trung bình), so với việc kiểm tra trong `list` hoặc `string`, vốn có độ phức tạp thời gian tăng dần theo độ dài dữ liệu.
Các method như `<set>.union()`, `<set>.intersection()`, hay `<set>.difference()` cũng có độ phức tạp thời gian hằng số (trung bình).

[type-set]: https://docs.python.org/3/library/stdtypes.html#set
[hashable]: https://docs.python.org/3.7/glossary.html#term-hashable
[type-frozenset]: https://docs.python.org/3/library/stdtypes.html#frozenset
