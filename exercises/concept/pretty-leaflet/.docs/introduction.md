<a id="string-formatting"></a>
# Định dạng chuỗi (string-formatting)

Kiểu dữ liệu `str` dựng sẵn của Python có thể được khởi tạo bằng hai method định dạng chuỗi mạnh mẽ: `f-strings` và `str.format()`.
Nội suy chuỗi với `f'{variable}'` được ưu tiên hơn vì cú pháp dễ đọc, đầy đủ và rất nhanh.
Khi cần một cách tiếp cận linh hoạt hơn hoặc hỗ trợ đa ngôn ngữ tốt hơn, `str.format()` cho phép bạn tạo ra hầu hết các biến thể `str` khác mà bạn cần.

<a id="literal-string-interpolation-f-string"></a>
# Nội suy chuỗi ký tự: f-string

Nội suy chuỗi ký tự là cách định dạng và đánh giá các biểu thức (*expression*) sang `str` nhanh chóng và hiệu quả bằng tiền tố `f` cùng dấu ngoặc nhọn `{object}`.
Cú pháp này có thể dùng với mọi loại dấu bao chuỗi như: dấu nháy đơn `'`, dấu nháy kép `"`, và với chuỗi nhiều dòng hoặc thoát ký tự thì dùng ba dấu nháy `'''` hoặc `"""`.

Trong ví dụ cơ bản về **f-string** dưới đây, biến `name` được hiển thị ở đầu chuỗi, còn biến `age` có kiểu `int` được chuyển thành `str` và hiển thị sau `' is '`.

```python
>>> name, age = 'Artemis', 21
>>> f'{name} is {age} years old.'
'Artemis is 21 years old.'
```

Biểu thức được đánh giá trong một `f-string` có thể là hầu hết mọi thứ — do đó bạn vẫn cần lưu ý các nguyên tắc an toàn khi làm sạch dữ liệu đầu vào.
Một số trong rất nhiều giá trị có thể được đánh giá bao gồm: `str`, số, biến, biểu thức số học, biểu thức điều kiện, kiểu dựng sẵn, slice, hàm, hoặc bất kỳ đối tượng nào có định nghĩa method `__str__` hay `__repr__`.
Một vài ví dụ:

```python
>>> waves = {'water': 1, 'light': 3, 'sound': 5}

>>> f'"A dict can be represented with f-string: {waves}."'
'"A dict can be represented with f-string: {\'water\': 1, \'light\': 3, \'sound\': 5}."'

>>> f'Tenfold the value of "light" is {waves["light"]*10}.'
'Tenfold the value of "light" is 30.'
```

Đầu ra của f-string hỗ trợ các cơ chế kiểm soát tương tự như _độ rộng_, _căn lề_, và _độ chính xác_ giống như `.format()`.
Nội suy chuỗi không thể dùng chung với GNU gettext API cho mục đích quốc tế hoá (I18N) và bản địa hoá (L10N); thay vào đó, bạn cần dùng `str.format()`.

<a id="strformat-method"></a>
# Method str.format()

`str.format()` cho phép thay thế các chỗ giữ chỗ (placeholder) nằm trong văn bản.
Các placeholder được xác định bằng chỉ số theo tên `{price}`, chỉ số theo số `{0}`, hoặc placeholder rỗng `{}`.
Giá trị của chúng được truyền vào dưới dạng tham số (*parameter*) trong method `str.format()`.
Ví dụ:

```python
>>> 'My text: {placeholder1} and {}.'.format(12, placeholder1='value1')
'My text: value1 and 12.'
```

`.format()` của Python hỗ trợ đầy đủ [ngôn ngữ đặc tả định dạng rút gọn][format-mini-language] để căn lề văn bản, chuyển đổi kiểu, v.v.

Cú pháp đặc tả định dạng đầy đủ là `{[<name>][!<conversion>][:<format_specifier>]}`:

- `<name>` có thể là placeholder có tên, một con số, hoặc để trống.
- `!<conversion>` là tuỳ chọn và phải là một trong ba giá trị: `!s` cho [`str()`][str-conversion], `!r` cho [`repr()`][repr-conversion], hoặc `!a` cho [`ascii()`][ascii-conversion].
  Mặc định, `str()` sẽ được sử dụng.
- `:<format_specifier>` là tuỳ chọn và có rất nhiều lựa chọn, được [liệt kê tại đây][format-specifiers].

Ví dụ về chuyển đổi đối với một ký tự ASCII có dấu phụ:

```python
>>> '{0!s}'.format('ë')
'ë'
>>> '{0!r}'.format('ë')
"'ë'"
>>> '{0!a}'.format('ë')
"'\\xeb'"

>>> 'She said her name is not {} but {!r}.'.format('Anna', 'Zoë')
"She said her name is not Anna but 'Zoë'."
```

Ví dụ về đặc tả định dạng, bạn có thể xem [thêm ví dụ ở cuối trang này][summary-string-format]:

```python
>>> "The number {0:d} has a representation in binary: '{0: >8b}'.".format(42)
"The number 42 has a representation in binary: '  101010'."
```

Bạn nên dùng `str.format()` cùng với [GNU gettext API][gnu-gettext-api] cho mục đích quốc tế hoá (I18N) và bản địa hoá (L10N).

[all-about-formatting]: https://realpython.com/python-formatted-output
[difference-formatting]: https://realpython.com/python-string-formatting/#2-new-style-string-formatting-strformat
[printf-style-docs]: https://docs.python.org/3/library/stdtypes.html#printf-style-string-formatting
[tuples]: https://www.w3schools.com/python/python_tuples.asp
[format-mini-language]: https://docs.python.org/3/library/string.html#format-specification-mini-language
[str-conversion]: https://www.w3resource.com/python/built-in-function/str.php
[repr-conversion]: https://www.w3resource.com/python/built-in-function/repr.php
[ascii-conversion]: https://www.w3resource.com/python/built-in-function/ascii.php
[format-specifiers]: https://www.python.org/dev/peps/pep-3101/#standard-format-specifiers
[summary-string-format]: https://www.w3schools.com/python/ref_string_format.asp
[template-string]: https://docs.python.org/3/library/string.html#template-strings
[gnu-gettext-api]: https://docs.python.org/3/library/gettext.html
