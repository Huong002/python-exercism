# Giới thiệu

Một [toán tử so sánh][comparisons] trong Python (_còn gọi là toán tử quan hệ trong Python_) xem xét _giá trị_ của hai [toán hạng][operand] và trả về giá trị boolean `True` hoặc `False` tuỳ theo điều kiện `comparison` có thoả mãn hay không.

Bảng dưới đây liệt kê các toán tử so sánh phổ biến nhất trong Python:

| Toán tử | Phép toán | Mô tả |
| -------- | -------------------------- | ------------------------------------------------------------------------- |
| `>` | "lớn hơn" | `a > b` là `True` nếu giá trị của `a` **lớn hơn hẳn** `b` |
| `<` | "nhỏ hơn" | `a < b` là `True` nếu giá trị của `a` **nhỏ hơn hẳn** `b` |
| `==` | "bằng" | `a == b` là `True` nếu giá trị của `a` **bằng chính xác** `b` |
| `>=` | "lớn hơn hoặc bằng" | `a >= b` là `True` nếu `a > b` hoặc `a == b` |
| `<=` | "nhỏ hơn hoặc bằng" | `a <= b` là `True` nếu `a < b` hoặc `a == b` |
| `!=` | "khác" | `a != b` là `True` nếu `a == b` là `False` |
| `is` | "đồng nhất" | `a is b` là `True` **_khi và chỉ khi_** `a` và `b` là cùng một _đối tượng_ |
| `is not` | "không đồng nhất" | `a is not b` là `True` **_khi và chỉ khi_** `a` và `b` **không** phải cùng một _đối tượng_ |
| `in` | "kiểm tra phần tử thuộc" | `a in b` là `True` nếu `a` là thành viên, tập con hoặc phần tử của `b` |
| `not in` | "kiểm tra không thuộc" | `a not in b` là `True` nếu `a` không phải là thành viên, tập con hoặc phần tử của `b` |

Tất cả đều có cùng mức độ ưu tiên (_cao hơn [phép toán boolean][boolean operations], nhưng thấp hơn phép toán số học hoặc bitwise_).

## So sánh giữa các kiểu dữ liệu khác nhau

Theo mặc định, các đối tượng thuộc các kiểu dữ liệu (*data type*) khác nhau (_trừ kiểu số_) không bao giờ được coi là bằng nhau.
Các instance không đồng nhất của một `class` cũng sẽ _**không**_ bằng nhau trừ khi `class` đó định nghĩa các method [rich comparison][rich comparisons] đặc biệt để tuỳ chỉnh hành vi so sánh mặc định của `object`.
Để biết thêm (rất nhiều) chi tiết, hãy xem mục [So sánh giá trị][value comparisons] trong tài liệu Python.

Các kiểu số (đa phần) là ngoại lệ của quy tắc khớp kiểu này.
Một `integer` **có thể** bằng một `float` (_hoặc một số [`octal`][octal] bằng một số [`hexadecimal`][hex]_), miễn là hai kiểu đó có thể chuyển đổi ngầm định để so sánh.

Với các kiểu số khác ([complex][complex numbers], [decimal][decimal numbers], [fractions][rational numbers]), toán tử so sánh được định nghĩa ở những trường hợp "hợp lý" (_nơi việc chuyển đổi ngầm định không làm thay đổi kết quả_), nhưng sẽ phát sinh `TypeError` nếu không thể chuyển đổi chính xác để so sánh.
Để tìm hiểu thêm về các quy tắc chuyển đổi số trong Python, hãy xem mục [chuyển đổi số học][arithmetic conversions] trong tài liệu Python.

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

# An int can be converted to a complex 
# number with a 0 imaginary part.
>>> 17 == complex(17)
True

# The fraction 2/5 can be converted to the float 0.4
>>> 0.4 == 2/5
True

>>> complex(2/5, 1/2) == complex(0.4, 0.5)
True
```

Mọi phép so sánh thứ tự giữa một số với `NaN` (_not a number_) đều trả về `False`.
Một hệ quả dễ gây nhầm lẫn trong định nghĩa `NaN` của Python là `NaN` không bao giờ bằng `NaN`.
Nếu bạn tò mò vì sao Python định nghĩa `NaN` theo cách này, [bài đăng trên Stack Overflow về NaN][so nan post] liên quan đến tiêu chuẩn quốc tế sẽ là một nguồn đọc rất thú vị.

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

## So sánh chuỗi

Chuỗi (`str`) được so sánh theo [_thứ tự từ điển_][lexographic order], dựa trên từng mã điểm Unicode riêng lẻ (_kết quả khi truyền từng mã điểm trong `str` vào hàm dựng sẵn [`ord()`][ord], vốn trả về một `int`_).
Nếu mọi mã điểm trong hai chuỗi đều khớp và _**theo đúng thứ tự**_, hai chuỗi được coi là bằng nhau.
Phép so sánh này được thực hiện theo từng cặp — ký tự đầu với đầu, ký tự thứ hai với thứ hai, v.v.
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

## So sánh các kiểu dữ liệu chứa

Các kiểu dữ liệu chứa (_`lists`, `tuples`, `sets`, `dicts`, v.v._) cũng được so sánh theo [_thứ tự từ điển_][lexographic order] — chúng bằng nhau nếu cả hai có cùng dữ liệu **và** cùng kiểu dữ liệu (_với `lists` và `tuples`, các phần tử còn phải có cùng **thứ tự**_), ngược lại là khác nhau.

```python
>>> [1, 2] == [1, 2]
True

# But if the data is not in the same order, they are not equal.
>>> [2, 1] == [1, 2]
False

# The same holds true for tuples
>>> (3,4,5) == (5,4,3)
False

# Length is also compared
>>> [1, 2] < [1, 2, 3]
True

# Comparing dicts
>>> {'name': 'John', 'age': 19} == {'name': 'John', 'age': 18}
False

>>> {'name': 'John', 'age': 19} == {'name': 'John', 'age': 19}
True
```

## Nối chuỗi phép so sánh

Các toán tử so sánh có thể được nối chuỗi _tuỳ ý_.
Lưu ý rằng biểu thức (*expression*) được đánh giá từ `left` sang `right`.
Ví dụ, `x < y <= z` tương đương với `x < y and y <= z`, ngoại trừ việc `y` chỉ được đánh giá **một lần duy nhất**.
Trong cả hai trường hợp, `z` sẽ _không_ được đánh giá **một chút nào** nếu `x < y` được xác định là `False`.
Cơ chế này thường được gọi là `short-circuit evaluation` — quá trình đánh giá sẽ dừng lại ngay khi giá trị chân lý của biểu thức đã được xác định.

`Short circuiting` được hỗ trợ bởi nhiều toán tử boolean, các hàm, cũng như phép nối chuỗi so sánh trong Python.
Không giống như nhiều ngôn ngữ lập trình khác như `C`, `C++`, `C#` và `Java`, các biểu thức nối chuỗi như `a < b < c` trong Python tuân theo [cách hiểu toán học][three way boolean comparison] và thứ tự ưu tiên thông thường.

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

## So sánh đồng nhất

Hai toán tử `is` và `is not` kiểm tra [_tính đồng nhất_][object identity] của đối tượng, khác với việc kiểm tra _giá trị_ của đối tượng.
Tính đồng nhất của một đối tượng không bao giờ thay đổi sau khi được tạo và có thể kiểm tra bằng hàm [`id()`][id function].

`<apple> is <orange>` trả về `True` **_khi và chỉ khi_** `id(<apple>)` == `id(<orange>)`.
`<apple> is not <orange>` cho kết quả ngược lại.

Vì mang tính chất singleton, `None` và `NotImplemented` luôn phải được so sánh bằng `is` và `is not`.
Xem tài liệu tham chiếu Python về [so sánh giá trị][value comparisons none] và [PEP 8][PEP8 programming recommendations] để biết thêm chi tiết về quy ước này.

```python

# A list of favorite numbers.
>>> my_fav_numbers = [1, 2, 3]

>>> your_fav_numbers = my_fav_numbers

>>> my_fav_numbers is your_fav_numbers
True

# The returned id will differ by system and Python version.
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

## So sánh thành viên

Hai toán tử `in` và `not in` kiểm tra _quan hệ thành viên_.
`<fish> in <soup>` trả về `True` nếu `<fish>` là thành viên của `<soup>` (_nếu `<fish>` là tập con hoặc nằm bên trong `<soup>`_), và trả về `False` trong trường hợp ngược lại.
`<fish> not in <soup>` trả về phép phủ định, hay _ngược lại_ của `<fish> in <soup>`.

Đối với kiểu chuỗi và bytes, `<name> in <fullname>` là `True` **_khi và chỉ khi_** `<name>` là chuỗi con của `<fullname>`.

```python

# A set of lucky numbers.
>>> lucky_numbers = {11, 22, 33}
>>> 22 in lucky_numbers
True

>>> 44 in lucky_numbers
False

# A dictionary of employee information.
>>> employee = {'name': 'John Doe', 'id': 67826, 'age': 33, 'title': 'ceo'}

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

# Tuỳ chỉnh hành vi so sánh

Bạn có thể tuỳ chỉnh hành vi so sánh cho đối tượng bằng cách cài đặt các `rich comparison methods`.
Để biết thêm thông tin, hãy xem [Hướng dẫn Python: lớp][classes], [Lớp và magic method trong Python (Dan Bader)][magic methods] và [Tên phương thức đặc biệt][dunder methods].

[PEP8 programming recommendations]: https://pep8.org/#programming-recommendations
[arithmetic conversions]: https://docs.python.org/3/reference/expressions.html?highlight=number%20conversion#arithmetic-conversions
[boolean operations]: https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not
[classes]: https://docs.python.org/3/tutorial/classes.html#classes
[comparisons]: https://docs.python.org/3/library/stdtypes.html?highlight=comparisons#comparisons
[complex numbers]: https://docs.python.org/3/library/functions.html#complex
[decimal numbers]: https://docs.python.org/3/library/decimal.html
[dunder methods]: https://docs.python.org/3/reference/datamodel.html#special-method-names
[hex]: https://docs.python.org/3/library/functions.html?highlight=hex#hex
[id function]: https://docs.python.org/3/library/functions.html#id
[lexographic order]: https://en.wikipedia.org/wiki/Lexicographic_order
[magic methods]: https://dbader.org/blog/python-dunder-methods
[object identity]: https://docs.python.org/3/reference/datamodel.html
[octal]: https://docs.python.org/3/library/functions.html?#oct
[operand]: https://www.computerhope.com/jargon/o/operand.htm
[ord]: https://docs.python.org/3/library/functions.html#ord
[rational numbers]: https://docs.python.org/3/library/fractions.html
[rich comparisons]: https://docs.python.org/3/reference/datamodel.html#object.__lt__
[so nan post]: https://stackoverflow.com/questions/1565164/what-is-the-rationale-for-all-comparisons-returning-false-for-ieee754-nan-values
[three way boolean comparison]: https://en.wikipedia.org/wiki/Three-way_comparison
[value comparisons none]: https://docs.python.org/3/reference/expressions.html?highlight=none#value-comparisons
[value comparisons]: https://docs.python.org/3/reference/expressions.html?highlight=nan#value-comparisons
