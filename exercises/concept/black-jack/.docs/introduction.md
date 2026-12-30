<a id="introduction"></a>
# Giới thiệu

<a id="comparisons"></a>
## So sánh

Python hỗ trợ các toán tử so sánh cơ bản sau đây:

| Toán tử  | Phép toán                 | Mô tả                                                                             |
| -------- | ------------------------- | --------------------------------------------------------------------------------- |
| `>`      | "lớn hơn"                 | `a > b` là `True` nếu giá trị của `a` lớn hơn **hẳn** `b`                         |
| `<`      | "nhỏ hơn"                 | `a < b` là `True` nếu giá trị của `a` nhỏ hơn **hẳn** `b`                         |
| `==`     | "bằng"                    | `a == b` là `True` nếu giá trị của `a` bằng **đúng** `b`                          |
| `>=`     | "lớn hơn hoặc bằng"       | `a >= b` là `True` nếu `a > b` HOẶC `a == b` về mặt giá trị                       |
| `<=`     | "nhỏ hơn hoặc bằng"       | `a <= b` là `True` nếu `a < b` hoặc `a == b` về mặt giá trị                       |
| `!=`     | "không bằng"              | `a != b` là `True` nếu `a == b` là `False`                                        |
| `is`     | "định danh"               | `a is b` là `True` **_khi và chỉ khi_** `a` và `b` là cùng một _đối tượng_        |
| `is not` | "phủ định định danh"      | `a is not b` là `True` nếu `a` và `b` **không** phải là cùng một _đối tượng_      |
| `in`     | "kiểm tra thành viên"     | `a in b` là `True` nếu `a` là thành viên, tập con, hoặc phần tử của `b`           |
| `not in` | "phủ định thành viên"     | `a not in b` là `True` nếu `a` không phải là thành viên, tập con, hoặc phần tử của `b` |

Tất cả chúng đều có cùng độ ưu tiên (_cao hơn độ ưu tiên của [các phép toán boolean][boolean operations], nhưng thấp hơn các phép toán số học hoặc thao tác bit_).

<a id="comparison-between-different-data-types"></a>
## So sánh giữa các kiểu dữ liệu khác nhau

Theo mặc định, các đối tượng thuộc các kiểu dữ liệu (*data type*) khác nhau (_ngoại trừ các kiểu số_) không bao giờ bằng nhau khi so sánh.
Các thực thể không đồng nhất của một `class` cũng sẽ _**không**_ được coi là bằng nhau trừ khi `class` đó định nghĩa các method [so sánh phong phú][rich comparisons] đặc biệt để tuỳ chỉnh hành vi so sánh mặc định của `object`.
Việc tuỳ chỉnh thông qua `rich comparisons` sẽ được đề cập trong một bài tập tiếp theo.
Để biết thêm (rất) nhiều chi tiết về chủ đề này, bạn có thể xem mục [So sánh giá trị][value comparisons] trong tài liệu Python.

Các kiểu số (phần lớn) là ngoại lệ đối với quy tắc khớp kiểu này.
Một `integer` **có thể** được coi là bằng một `float` (_hoặc một số [`octal`][octal] bằng một số [`hexadecimal`][hex]_), miễn là các kiểu đó có thể được chuyển đổi ngầm định để so sánh.

Đối với các kiểu số khác trong thư viện chuẩn (*standard library*) của Python ([complex][complex numbers], [decimal][decimal numbers], [fractions][rational numbers]), các toán tử so sánh được định nghĩa ở những nơi "hợp lý" (_nơi việc chuyển đổi ngầm định không làm thay đổi kết quả_), nhưng sẽ ném ra `TypeError` nếu các đối tượng bên dưới không thể chuyển đổi chính xác để so sánh.
Để biết thêm thông tin về các quy tắc Python dùng cho việc _chuyển đổi số_, hãy xem mục [chuyển đổi số học][arithmetic conversions] trong tài liệu Python.

```python
>>> import fractions

# A string cannot be converted to an int.
>>> 17 == '17'
False

# An int can be converted to float for comparison.
>>> 17 == 17.0
True

# The fraction 6/3 can be converted to the int 2
# The int 2 can be converted to 0b10 in binary.
>>> 6/3 == 0b10
True

# An int can be converted to a complex number with a 0 imaginary part.
>>> 17 == complex(17)
True

# The fraction 2/5 can be converted to the float 0.4
>>> 0.4 == 2/5
True

>>> complex(2/5, 1/2) == complex(0.4, 0.5)
True
```

Mọi phép so sánh có thứ tự giữa một số với một giá trị `NaN` (_not a number_) đều trả về `False`.
Một tác dụng phụ dễ gây nhầm lẫn trong định nghĩa `NaN` của Python là `NaN` không bao giờ bằng `NaN`.

```python
>>> x = float('NaN')

>>> 3 < x
False

>>> x < 3
False

# NaN never compares equal to NaN
>>> x == x
False
```

<a id="comparing-strings"></a>
## So sánh chuỗi

Không giống như các con số, chuỗi (`str`) được so sánh theo [_thứ tự từ điển_][lexographic order], dựa trên từng mã điểm (code point) Unicode của chúng (_kết quả khi truyền từng code point trong `str` vào hàm dựng sẵn [`ord()`][ord], hàm này trả về một `int`_).
Nếu tất cả các code point trong cả hai chuỗi đều khớp nhau và nằm _**theo cùng một thứ tự**_, hai chuỗi được coi là bằng nhau.
Phép so sánh này được thực hiện theo từng cặp — ký tự đầu với ký tự đầu, ký tự thứ hai với ký tự thứ hai, v.v.
Trong Python 3.x, `str` và `bytes` không thể bị ép kiểu hay so sánh trực tiếp với nhau.

```python
>>> 'Python' > 'Rust'
False

>>> 'Python' > 'JavaScript'
True

# Examples with Mandarin.
# hello < goodbye
>>> '你好' < '再见'
True

# ord() of first characters
>>> ord('你'), ord('再')
(20320, 20877)

# ord() of second characters
>>> ord('好'), ord('见')
(22909, 35265)

# And with Korean words.
# Pretty < beautiful.
>>> '예쁜' < '아름다운'
False

>>> ord('예'), ord('아')
(50696, 50500)
```

<a id="comparison-chaining"></a>
## So sánh nối tiếp

Các toán tử so sánh có thể được nối tiếp _một cách tuỳ ý_ — nghĩa là bạn có thể kết hợp chúng theo bất kỳ tổ hợp và độ dài nào.
Lưu ý rằng việc tính toán một biểu thức (*expression*) diễn ra từ `left` sang `right`.

Ví dụ, `x < y <= z` tương đương với `x < y` `and` `y <= z`, ngoại trừ việc `y` **chỉ được tính toán một lần**.
Trong cả hai trường hợp, `z` sẽ _không_ được tính toán **chút nào** khi `x < y` được xác định là `False`.
Cơ chế này thường được gọi là `short-circuit evaluation` — quá trình tính toán sẽ dừng lại ngay khi giá trị chân lý của biểu thức đã được xác định.

Cơ chế `Short circuiting` được hỗ trợ bởi nhiều toán tử boolean, các hàm và cả phép so sánh nối tiếp trong Python.
Không giống như nhiều ngôn ngữ lập trình khác như `C`, `C++`, `C#`, và `Java`, các biểu thức nối tiếp như `a < b < c` trong Python tuân theo [cách hiểu toán học][three way boolean comparison] và thứ tự ưu tiên thông thường.

```python
>>> x = 2
>>> y = 5
>>> z = 10

>>> x < y < z
True

>>> x < y > z
False

>>> x > y < z
False
```

<a id="comparing-object-identity"></a>
## So sánh định danh đối tượng

Các toán tử `is` và `is not` kiểm tra [_định danh_][object identity] của đối tượng, khác với việc so sánh _giá trị_ của đối tượng.
Định danh của một đối tượng không bao giờ thay đổi sau khi được tạo ra và có thể tìm được bằng hàm [`id()`][id function].

`<apple> is <orange>` cho kết quả `True` _**khi và chỉ khi**_ `id(<apple>)` == `id(<orange>)`.
`<apple> is not <orange>` cho kết quả ngược lại.

Vì mang tính chất singleton, `None` và `NotImplemented` luôn nên được so sánh với các giá trị khác bằng `is` và `is not`.
Hãy xem tài liệu tham chiếu của Python về [so sánh giá trị][value comparisons none] và [PEP 8][pep8 programming recommendations] để biết thêm chi tiết về quy ước này.

```python
>>> my_fav_numbers = [1, 2, 3]

>>> your_fav_numbers = my_fav_numbers

>>> my_fav_numbers is your_fav_numbers
True

# The returned id will differ by system and python version.
>>> id(my_fav_numbers)
4517478208

# your_fav_numbers is only an alias pointing to the original my_fav_numbers object.
# Assigning a new name does not create a new object.
>>> id(your_fav_numbers)
4517478208


>>> my_fav_numbers is not your_fav_numbers
False

>>> my_fav_numbers is not None
True

>>> my_fav_numbers is NotImplemented
False
```

<a id="membership-comparisons"></a>
## So sánh thành viên

Các toán tử `in` và `not in` kiểm tra tư cách _thành viên_.
`<fish> in <soup>` trả về `True` nếu `<fish>` là thành viên của `<soup>` (_nếu `<fish>` là tập con hoặc nằm trong `<soup>`_), và trả về `False` trong trường hợp ngược lại.
`<fish> not in <soup>` trả về phủ định, hay _ngược lại_ với `<fish> in <soup>`.

Đối với kiểu chuỗi và kiểu bytes, `<name> in <fullname>` là `True` _**khi và chỉ khi**_ `<name>` là một chuỗi con của `<fullname>`.

```python
# A set of lucky numbers.
>>> lucky_numbers = {11, 22, 33}
>>> 22 in lucky_numbers
True

>>> 44 in lucky_numbers
False

# A dictionary of employee information.
>>> employee = {'name': 'John Doe', 
                'id': 67826, 'age': 33, 
                'title': 'ceo'}

# Checking for the membership of certain keys.
>>> 'age' in employee
True

>>> 33 in employee
False

>>> 'lastname' not in employee
True

# Checking for substring membership
>>> name = 'Super Batman'
>>> 'Bat' in name
True

>>> 'Batwoman' in name
False
```

[arithmetic conversions]: https://docs.python.org/3/reference/expressions.html?highlight=number%20conversion#arithmetic-conversions
[boolean operations]: https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not
[complex numbers]: https://docs.python.org/3/library/functions.html#complex
[decimal numbers]: https://docs.python.org/3/library/decimal.html
[hex]: https://docs.python.org/3/library/functions.html?highlight=hex#hex
[id function]: https://docs.python.org/3/library/functions.html#id
[lexographic order]: https://en.wikipedia.org/wiki/Lexicographic_order
[object identity]: https://docs.python.org/3/reference/datamodel.html
[octal]: https://docs.python.org/3/library/functions.html?#oct
[ord]: https://docs.python.org/3/library/functions.html#ord
[pep8 programming recommendations]: https://pep8.org/#programming-recommendations
[rational numbers]: https://docs.python.org/3/library/fractions.html
[rich comparisons]: https://docs.python.org/3/reference/datamodel.html#object.__lt__
[three way boolean comparison]: https://en.wikipedia.org/wiki/Three-way_comparison
[value comparisons none]: https://docs.python.org/3/reference/expressions.html?highlight=none#value-comparisons
[value comparisons]: https://docs.python.org/3/reference/expressions.html?highlight=nan#value-comparisons