<a id="about"></a>
# Giới thiệu

<a id="string-formatting-in-python"></a>
## Định dạng chuỗi trong Python

Định dạng chuỗi là quá trình chuyển đổi các giá trị thành chuỗi (*string*) và chèn chúng vào một mẫu chuỗi.
[Zen of Python][zen-of-python] khẳng định rằng nên có "một cách _rõ ràng_ để làm một việc gì đó trong Python".
Nhưng khi nói đến định dạng chuỗi, mọi thứ lại có phần... _ít zen hơn_.

Bạn có thể sẽ ngạc nhiên khi biết rằng có tới **bốn** cách chính để định dạng chuỗi trong Python — mỗi cách phù hợp với một tình huống khác nhau.
Một phần là do lịch sử phát triển lâu dài của Python, và một phần là do các yêu cầu như quốc tế hoá hoặc làm sạch dữ liệu đầu vào.
Chúng ta sẽ bắt đầu từ công cụ mới nhất trong bộ công cụ định dạng chuỗi rồi đi ngược về kiểu định dạng "kiểu cũ" hay "kiểu `printf()`".

<a id="literal-string-interpolation-the-f-string"></a>
## Nội suy chuỗi ký tự: `f-string`

Được giới thiệu trong [Python 3.6][pep-0498], [`f-string`][f-string] (_viết tắt của "formatted strings"_) hay [nội suy chuỗi ký tự (*literal string interpolation*)][string-interpolation] là một cách nhanh chóng và hiệu quả để tính toán (và định dạng) các biểu thức (*expression*) và chuỗi thành kiểu `str` bằng cách thêm tiền tố `f` (hoặc `F`) trước dấu nháy (_như thế này: `f'{object}'`_).

`f-string` có thể dùng với mọi kiểu dấu bao chuỗi, chẳng hạn như chuỗi một dòng (`'` hoặc `"`) và chuỗi nhiều dòng (`'''` hoặc `"""`).
Bất kỳ biến (*variable*), biểu thức hoặc kiểu dữ liệu (*data type*) nào đặt bên trong `{}` sẽ được tính toán trước, sau đó chuyển đổi sang `str`, rồi cuối cùng nối với các `str` bên ngoài dấu ngoặc nhọn.

Trong ví dụ này, chúng ta chèn giá trị của hai biến vào một câu (một `str` và một `float`):

```python
>>> name = 'eighth'
>>> value = 1/8

# The f-string, using the two values.
# The .2f format code truncates, so the value displays as 0.12.
>>> f'An {name} is approximately {value:.2f}.'
'An eighth is approximately 0.12.'
```

Các biểu thức được tính toán có thể là hầu như bất cứ thứ gì.
Một số khả năng đa dạng có thể được tính toán bao gồm: `str`, số, biến, biểu thức số học, biểu thức điều kiện, kiểu dữ liệu tích hợp sẵn, slice, hàm (*function*), lambda, comprehension, hoặc **bất kỳ** đối tượng (*object*) nào có định nghĩa method `__str__` hoặc `__repr__`.

Đi từ đơn giản đến phức tạp:

**Chèn một biến** — cách dùng đơn giản nhất của `f-string` là đặt trực tiếp một biến vào trong chuỗi.

```python
# Assigning a variable.
>>> name = "World"

# Inserting that variable.
>>> f'Hello, {name}!'
'Hello, World!'
```

**Biểu thức bên trong `{}`** — bất kỳ biểu thức Python hợp lệ nào cũng có thể được tính toán bên trong cặp ngoặc nhọn.
Lưu ý rằng việc dùng dấu nháy kép bên trong `f-string` bao bằng dấu nháy đơn (hoặc ngược lại) sẽ giúp tránh phải dùng ký tự thoát (*escape sequence*):

```python
# A dictionary of key:value pairs.
>>> waves = {'water': 1, 'light': 3, 'sound': 5}

# Inserting the whole dict.
>>> f'Wave ranks: {waves}'
"Wave ranks: {'water': 1, 'light': 3, 'sound': 5}"

# An expression can be evaluated inline:
>>> f"Tenfold the value of 'light' is {waves['light'] * 10}."
"Tenfold the value of 'light' is 30."

# A method call can also be evaluated inline:
>>> f'{"hello world!".title()} is a classic greeting.'
'Hello World! is a classic greeting.'

# An f-string can be nested inside another f-string:
>>> f"{f'hello world!'.title()} is a classic greeting."
'Hello World! is a classic greeting.'
```

**Định dạng đầu ra** — bạn có thể dùng [ngôn ngữ con đặc tả định dạng (*format specification mini-language*)][format-mini-language] để kiểm soát căn lề, độ chính xác của số và nhiều tuỳ chọn khác.
Phần đặc tả định dạng nằm sau giá trị, phân cách bằng dấu `:`.

```python
# Right-align a value to ten characters, and round it to 3 decimal places.
>>> value = 1 / 7
>>> f'One seventh is {value:10.3f}.'
'One seventh is      0.143.'

# A format specification can be set using variables as well.
>>> padding = 10
>>> precision = 3
>>> f'One seventh is {value:{padding}.{precision}f}.'
'One seventh is      0.143.'
```

**Kết hợp tất cả lại với nhau** — biến, biểu thức, lời gọi hàm và định dạng đầu ra:

```python
>>> precision = 3
>>> f"{30e8 * 111_000:6.{precision}e}"
'3.330e+14'

>>> verb = 'meet'
>>> the_end = ['end', 'of', 'transmission']
>>> f'"Have a {"NICE".lower()} day, I will {verb} you after {30e8 * 111_000:6.{precision}e} light-years."{the_end}'
'"Have a nice day, I will meet you after 3.330e+14 light-years."[\'end\', \'of\', \'transmission\']'

# Did you notice the escaped single-quotes in the previous example?
# Using double quotes instead of single quotes for the f-string means the list's single-quoted strings print cleanly.
>>> f"Have a nice day. {the_end}"
"Have a nice day. ['end', 'of', 'transmission']"
```

Có hai hạn chế chính cần lưu ý.
Biểu thức trong `f-string` không được để trống.
[Ngoài ra, trước Python 3.12, chúng không thể chứa comment.][pep-0701]

```python
>>> f"An empty expression will error: {}"
SyntaxError: f-string: empty expression not allowed

>>> word = 'word'
>>> f"""A comment in a triple quoted f-string: {
    word # I chose a nice variable
}"""
'A comment in a triple quoted f-string: word'
```

~~~~exercism/caution
Không thể dùng nội suy chuỗi cùng với [GNU gettext API][gettext] cho việc quốc tế hoá (I18N) và bản địa hoá (L10N), vì vậy bạn nên dùng lớp (*class*) `string.Template` hoặc method `str.format()` được trình bày bên dưới thay cho `f-string` trong mọi tình huống dịch thuật cần "bọc chuỗi".

Cũng cần lưu ý rằng việc dùng biểu thức bên trong cặp ngoặc `{}` của `f-string` tương tự như dùng `eval()` hoặc `exec()`, nên không thật sự an toàn và **không bao giờ** nên dùng với dữ liệu đầu vào từ người dùng.

[gettext]: https://docs.python.org/3/library/gettext.html
~~~~

<a id="the-strformat-method"></a>
## Method `str.format()`

Method [`str.format()`][str-format] thay thế các vị trí giữ chỗ (*placeholder*) trong chuỗi bằng các giá trị được truyền làm đối số (*argument*) cho hàm.
Các placeholder được nhận diện bằng tên (`{price}`), số (`{0}` hoặc chỉ số), hoặc thậm chí là placeholder rỗng (_theo vị trí_) `{}`.

Ví dụ:

```python
# A named placeholder and a positional placeholder.
>>> 'My text: {placeholder_1} and {}.'.format(12, placeholder_1='named placeholder')
'My text: named placeholder and 12.'
```

Cũng giống như `f-string`, `str.format()` của Python hỗ trợ hàng loạt [bộ đặc tả định dạng ngôn ngữ con][format-mini-language] dùng để căn lề văn bản, cắt bớt số thực và nhiều thao tác khác.

Mẫu đặc tả định dạng đầy đủ có dạng `{[<name>][!<conversion>][:<format_specifier>]}`:

- `<name>` có thể là tên placeholder, một con số, hoặc để trống.
- `!<conversion>` là tuỳ chọn và phải là một trong ba phép chuyển đổi sau: `!s` cho [`str()`][str-conversion], `!r` cho [`repr()`][repr-conversion] hoặc `!a` cho [`ascii()`][ascii-conversion].
  Mặc định, `str()` sẽ được sử dụng.
- `:<format_specifier>` là tuỳ chọn và kiểm soát cách hiển thị giá trị.
  Thông tin chi tiết về các tuỳ chọn khả dụng có thể [xem tại đây][format-specifiers].

Ví dụ về các phép chuyển đổi cho một chữ cái có dấu phụ:

```python
# Fills in the object at index zero, converted to a string.
>>> 'An e with an umlaut: {0!s}'.format('ë')
'An e with an umlaut: ë'


# Fills in the object at index zero, converted to a repr.
>>> 'An e with an umlaut (object representation): {0!r}'.format('ë')
"An e with an umlaut (object representation): 'ë'"


# Fills in the object at index zero, converted to ASCII.
>>> 'An e with an umlaut converted into ASCII: {0!a}'.format('ë')
"An e with an umlaut converted into ASCII: '\xeb'"


# Fills in the object in the first position,
# then fills in the object in the second position formatted as a repr.
>>> 'She said her name is not {} but {!r}.'.format('Chloe', 'Zoë')
"She said her name is not Chloe but 'Zoë'."
```

Ví dụ về các bộ đặc tả định dạng thông dụng:

```python
# Integer and binary/hex representations of the same number.
>>> my_num = 42
>>> f"{my_num} in binary is {my_num:b}. In hex, it is {my_num:x}"
"42 in binary is 101010. In hex, it is 2a"

# Alignment: left (<), right (>), and center (^) using up to ten characters total.
>>> f"[{"left":<10}] [{"right":>10}] [{"center":^10}]"
"[left      ] [     right] [  center  ]"

# Float precision and scientific notation (up to three decimal places).
>>> pi = 3.141592653589793
>>> f"Fixed: {pi:.3}  Scientific: {pi:.3e}"
"Fixed: 3.142  Scientific: 3.142e+00"

# Thousands separator and percentage.
>>> balance = 1000
>>> rate = 0.0225
>>> f"Balance: ${balance:,.0f}  Interest rate: {rate:.1%}"
"Balance: $1,000  Interest rate: 2.2%"

# Putting it all together:
>>> items = [("Widget", 1250, 9.991), ("Gadget", 37, 24.503), ("Doohickey", 4, 149.002)]
>>> header = f"{"Item":<12} {"Qty":>6} {"Price":>9}"
>>> print(header)
Item            Qty     Price
>>> for name, qty, price in items:
...     print(f"{name:<12} {qty:>6} {price:>9.2f}")
Widget         1250      9.99
Gadget           37     24.50
Doohickey         4    149.00
```

Nhiều ví dụ khác được trình bày ở cuối [tài liệu này][summary-string-format].


<a id="-formatting-or-printf-style-formatting"></a>
## Định dạng `%`, hay định dạng kiểu `printf()`

Sử dụng toán tử `%` để định dạng là phương pháp định dạng chuỗi lâu đời nhất trong Python.
Nó bắt nguồn từ ngôn ngữ C và cho phép dùng các đối số theo vị trí để tạo một `str`.

Phương pháp này đã được thay thế bởi cả `f-string` lẫn `str.format()`, đó là lý do định dạng `%` còn có biệt danh là _"Old Style"_.
Nó vẫn có thể xuất hiện trong Python 2 và/hoặc mã nguồn cũ.
Mặc dù vẫn chạy được trong Python 3.x, định dạng `%` thường được tránh vì dễ gây lỗi, kém hiệu quả hơn, có ít tuỳ chọn hơn, và bất kỳ sự không khớp nào giữa placeholder và đối số đều có thể raise một ngoại lệ (*exception*).
Cách dùng toán tử `%` tương tự như [`printf()`][printf-style-docs], nên đôi khi nó cũng được gọi là _định dạng `printf`_.

```python
# Assigning a variable.
>>> name = "Anna-conda"

# Building a string using %.
>>> "The snake's name is %s." % name
"The snake's name is Anna-conda."
```

Trong ví dụ trên, toán tử `%` thay thế placeholder `%s` bằng biến `name` tại runtime.
Nếu bạn muốn thêm nhiều biến vào chuỗi, bạn cần cung cấp một [tuple][tuples] chứa một đối tượng cho mỗi placeholder sau dấu `%`:

```python
# Assigning variables.
>>> name = "Billy the Kid"
>>> fruit = "grapes"

# Building a string using %.
>>> "Surprisingly, %s's favorite snack was %s." %(name, fruit)
"Surprisingly, Billy the Kid's favorite snack was grapes."
```

<a id="template-strings"></a>
## Template String

[`string.Template()`][string-template] (_không nhầm lẫn với [t-strings][t-strings] của Python 3.14_) là một lớp thuộc module `string` (_khác với kiểu `str` tích hợp sẵn_), vốn là một phần của thư viện chuẩn (*standard library*) Python nhưng phải được import để sử dụng.
Template string hỗ trợ thay thế dựa trên ký hiệu `$`, đơn giản hơn và ít tính năng hơn nhiều so với các tuỳ chọn khác được nhắc đến ở đây.
Tuy nhiên, chúng lại rất hữu ích cho việc quốc tế hoá phức tạp hoặc làm sạch dữ liệu đầu vào từ bên ngoài.

`string.Template` được xem là an toàn hơn đối với dữ liệu đầu vào không đáng tin cậy từ người dùng vì nó ngăn việc tính toán biểu thức tuỳ ý hoặc truy cập attribute của đối tượng, nhờ đó giảm thiểu các cuộc tấn công tiêm chuỗi định dạng (*format-string injection*).

```python
>>> from string import Template

>>> name = "Anna-Conda"

# Creating a Template with placeholder text.
>>> template_string = Template("The snake called `$snake_name` has escaped!")

# Calling .substitute() to replace the placeholder with a value.
>>> template_string.substitute(snake_name=name)
'The snake called `Anna-Conda` has escaped!'
```

Bạn có thể tìm hiểu thêm về `string.Template` trong [tài liệu][string-template] Python.


<a id="how-do-you-choose-which-formatting-method-to-use"></a>
## Làm sao để chọn phương pháp định dạng phù hợp?

Với tất cả các tuỳ chọn và ngôn ngữ con này, làm thế nào để bạn quyết định nên chọn cách nào khi định dạng chuỗi trong Python?
Dưới đây là một vài hướng dẫn nhanh:

1. [`f-string`][f-string] là cách mới nhất và dễ đọc nhất.
  Nếu bạn không cần quốc tế hoá, đây nên là phương pháp được ưu tiên cho Python 3.6+.

2. [`str.format()`][str-format] linh hoạt, mạnh mẽ, và tương thích với cả [`gnu gettext`][gettext] lẫn hầu hết các phiên bản Python.

3. Nếu điều bạn cần là sự đơn giản, an toàn và/hoặc quốc tế hoá chuyên sâu, [`string.Template()`][string-template] có thể được dùng để giảm thiểu rủi ro khi cần xử lý dữ liệu đầu vào từ người dùng cũng như khi bọc các chuỗi dịch thuật.

4. Toán tử `%` nhìn chung được xem là lỗi thời đối với code mới, dù nó vẫn hoạt động trong Python hiện đại.
  Chủ yếu nên dùng nó để tương thích với các codebase cũ hơn.
  Định dạng `%` dễ gây lỗi hơn (và ít tính năng hơn) so với các phương pháp khác, đồng thời có thể gây ra vấn đề khi hiển thị các ký tự không thuộc ASCII.
  Hãy kiểm tra bản phân phối Python cụ thể của bạn để biết chi tiết hỗ trợ nếu bạn dự định sử dụng nó.

Nếu bạn muốn tìm hiểu sâu hơn, [tất cả về định dạng chuỗi][all-about-formatting] và [Python String Formatting Best Practices][formatting-best-practices] là những điểm khởi đầu tốt.

[all-about-formatting]: https://realpython.com/python-formatted-output
[ascii-conversion]: https://www.w3resource.com/python/built-in-function/ascii.php
[f-string]: https://docs.python.org/3/reference/lexical_analysis.html#f-strings
[format-mini-language]: https://docs.python.org/3/library/string.html#format-specification-mini-language
[format-specifiers]: https://www.python.org/dev/peps/pep-3101/#standard-format-specifiers
[formatting-best-practices]: https://realpython.com/python-string-formatting/
[gettext]: https://docs.python.org/3/library/gettext.html
[pep-0498]: https://peps.python.org/pep-0498/
[pep-0701]: https://peps.python.org/pep-0701/
[printf-style-docs]: https://docs.python.org/3/library/stdtypes.html#printf-style-string-formatting
[repr-conversion]: https://www.w3resource.com/python/built-in-function/repr.php
[str-conversion]: https://www.w3resource.com/python/built-in-function/str.php
[str-format]: https://realpython.com/python-string-formatting/#2-new-style-string-formatting-strformat
[string-interpolation]: https://en.wikipedia.org/wiki/String_interpolation
[string-template]: https://docs.python.org/3/library/string.html#string.Template
[summary-string-format]: https://www.w3schools.com/python/ref_string_format.asp
[t-strings]: https://realpython.com/python-t-strings/
[tuples]: https://www.w3schools.com/python/python_tuples.asp
[zen-of-python]: https://www.python.org/dev/peps/pep-0020/
