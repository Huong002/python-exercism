<a id="introduction"></a>
# Giới thiệu

Một [toán tử so sánh][comparisons] trong Python (_còn gọi là toán tử quan hệ Python_) sẽ xem xét _giá trị_ của hai [toán hạng][operand] và trả về giá trị boolean `True` hoặc `False` tuỳ theo điều kiện `comparison` có được thoả mãn hay không.

Bảng dưới đây liệt kê các toán tử so sánh phổ biến nhất trong Python:

| Toán tử | Phép toán | Mô tả |
| -------- | -------------------------- | ------------------------------------------------------------------------- |
| `>` | "lớn hơn" | `a > b` là `True` nếu giá trị của `a` **lớn hơn hẳn** `b` |
| `<` | "nhỏ hơn" | `a < b` là `True` nếu giá trị của `a` **nhỏ hơn hẳn** `b` |
| `==` | "bằng" | `a == b` là `True` nếu giá trị của `a` **bằng đúng** giá trị của `b` |
| `>=` | "lớn hơn hoặc bằng" | `a >= b` là `True` nếu giá trị của `a > b` HOẶC `a == b` |
| `<=` | "nhỏ hơn hoặc bằng" | `a <= b` là `True` nếu giá trị của `a < b` hoặc `a == b` |
| `!=` | "không bằng" | `a != b` là `True` nếu `a == b` là `False` |
| `is` | "đồng nhất" | `a is b` là `True` **_khi và chỉ khi_** `a` và `b` là cùng một _đối tượng_ |
| `is not` | "phủ định đồng nhất" | `a is not b` là `True` **_khi và chỉ khi_** `a` và `b` **không** phải là cùng một _đối tượng_ |
| `in` | "kiểm tra phần tử thuộc" | `a in b` là `True` nếu `a` là thành viên, tập con hoặc phần tử của `b` |
| `not in` | "phủ định kiểm tra thuộc" | `a not in b` là `True` nếu `a` không phải là thành viên, tập con hoặc phần tử của `b` |

Tất cả chúng đều có cùng độ ưu tiên (_cao hơn [các phép toán Boolean][boolean operations], nhưng thấp hơn các phép toán số học hoặc thao tác bit_).

<a id="comparison-between-different-data-types"></a>
## So sánh giữa các kiểu dữ liệu khác nhau

Các đối tượng thuộc kiểu dữ liệu (*data type*) khác nhau (_ngoại trừ các kiểu số_) mặc định sẽ không bao giờ so sánh bằng nhau.
Các thể hiện không đồng nhất của một `class` cũng sẽ _**không**_ được coi là bằng nhau trừ khi `class` đó định nghĩa các phương thức đặc biệt để tuỳ chỉnh hành vi so sánh mặc định của `object`.

Các kiểu số (phần lớn) là ngoại lệ đối với quy tắc khớp kiểu này.
Một `integer` **có thể** được coi là bằng một `float` (_hoặc một [`octal`][octal] bằng một [`hexadecimal`][hex]_), miễn là các kiểu có thể được chuyển đổi ngầm định để so sánh.

Đối với các kiểu số khác ([complex][complex numbers], [decimal][decimal numbers], [fractions][rational numbers]), các toán tử so sánh được định nghĩa ở những nơi chúng "hợp lý" (_nơi việc chuyển đổi ngầm định không làm thay đổi kết quả_), nhưng sẽ ném ra ngoại lệ (*exception*) `TypeError` nếu các đối tượng bên dưới không thể được chuyển đổi chính xác để so sánh.

<a id="comparing-object-identity"></a>
## So sánh định danh đối tượng

Các toán tử `is` và `is not` kiểm tra [_định danh_][object identity] của đối tượng, trái ngược với _giá trị_ của đối tượng.
Định danh của một đối tượng không bao giờ thay đổi sau khi tạo và có thể lấy được bằng cách dùng hàm [`id()`][id function].

`<apple> is <orange>` được đánh giá là `True` _**khi và chỉ khi**_ `id(<apple>)` == `id(<orange>)`.
`<apple> is not <orange>` trả về kết quả ngược lại.

<a id="membership-comparisons"></a>
## So sánh quan hệ thành viên

Các toán tử `in` và `not in` kiểm tra quan hệ _thành viên_.
`<fish> in <soup>` được đánh giá là `True` nếu `<fish>` là thành viên của `<soup>` (_nếu `<fish>` là tập con hoặc nằm bên trong `<soup>`_), và trả về `False` trong trường hợp ngược lại.
`<fish> not in <soup>` trả về phủ định, hay _giá trị đối lập của_ `<fish> in <soup>`.

Với kiểu chuỗi và bytes, `<name> in <fullname>` là `True` _**khi và chỉ khi**_ `<name>` là chuỗi con của `<fullname>`.

[boolean operations]: https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not
[comparisons]: https://docs.python.org/3/library/stdtypes.html?highlight=comparisons#comparisons
[complex numbers]: https://docs.python.org/3/library/functions.html#complex
[decimal numbers]: https://docs.python.org/3/library/decimal.html
[hex]: https://docs.python.org/3/library/functions.html?highlight=hex#hex
[id function]: https://docs.python.org/3/library/functions.html#id
[object identity]: https://docs.python.org/3/reference/datamodel.html
[octal]: https://docs.python.org/3/library/functions.html?#oct
[operand]: https://www.computerhope.com/jargon/o/operand.htm
[rational numbers]: https://docs.python.org/3/library/fractions.html
