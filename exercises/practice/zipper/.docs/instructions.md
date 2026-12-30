<a id="instructions"></a>
# Hướng dẫn

Tạo một zipper cho cây nhị phân.

[Zipper][zipper] là một cách thuần hàm để duyệt và thao tác bên trong một cấu trúc dữ liệu.
Về cơ bản, chúng chứa một cấu trúc dữ liệu và một pointer trỏ vào cấu trúc dữ liệu đó (được gọi là focus).

Ví dụ, với một cây hoa hồng (rose tree, trong đó mỗi nút chứa một giá trị và một danh sách các nút con), một zipper có thể hỗ trợ các thao tác sau:

- `from_tree` (lấy một zipper từ một cây hoa hồng, focus nằm ở nút gốc)
- `to_tree` (lấy lại cây hoa hồng từ zipper)
- `value` (lấy giá trị của nút focus)
- `prev` (di chuyển focus sang nút con trước đó của cùng một nút cha, trả về một zipper mới)
- `next` (di chuyển focus sang nút con tiếp theo của cùng một nút cha, trả về một zipper mới)
- `up` (di chuyển focus lên nút cha, trả về một zipper mới)
- `set_value` (đặt giá trị cho nút focus, trả về một zipper mới)
- `insert_before` (chèn một cây con mới vào trước nút focus, cây con đó trở thành `prev` của nút focus, trả về một zipper mới)
- `insert_after` (chèn một cây con mới vào sau nút focus, cây con đó trở thành `next` của nút focus, trả về một zipper mới)
- `delete` (xoá nút focus và tất cả các cây con, focus di chuyển sang nút `next` nếu có thể, nếu không thì sang nút `prev` nếu có thể, còn lại thì lên nút cha, trả về một zipper mới)

[zipper]: https://en.wikipedia.org/wiki/Zipper_%28data_structure%29
