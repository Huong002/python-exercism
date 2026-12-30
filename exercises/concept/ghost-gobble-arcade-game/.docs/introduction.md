# Giới thiệu

Python biểu diễn giá trị đúng và sai bằng kiểu [`bool`][bools], vốn là lớp con của `int`.
Kiểu dữ liệu (*data type*) này chỉ có hai giá trị: `True` và `False`.
Bạn có thể gán các giá trị này cho một biến:

```python
>>> true_variable = True
>>> false_variable = False
```

Chúng ta có thể đánh giá các biểu thức (*expression*) Boolean bằng ba toán tử `and`, `or`, và `not`:

```python
>>> true_variable = True and True
>>> false_variable = True and False

>>> true_variable = False or True
>>> false_variable = False or False

>>> true_variable = not False
>>> false_variable = not True
```

[bools]: https://docs.python.org/3/library/stdtypes.html#typebool
