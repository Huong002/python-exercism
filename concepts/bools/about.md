# Giới thiệu

Python biểu diễn giá trị đúng và sai bằng kiểu [`bool`][bools], là một lớp con của `int`.
Kiểu này chỉ có hai giá trị Boolean: `True` và `False`.
Bạn có thể gán các giá trị này cho một biến và kết hợp chúng bằng các [toán tử Boolean][boolean-operators] (`and`, `or`, `not`):


```python
>>> true_variable = True and True
>>> false_variable = True and False

>>> true_variable = False or True
>>> false_variable = False or False

>>> true_variable = not False
>>> false_variable = not True
```

Các [toán tử Boolean][boolean-operators] sử dụng cơ chế _đánh giá ngắn mạch_ (short-circuit evaluation), nghĩa là biểu thức (*expression*) ở vế phải của toán tử chỉ được đánh giá khi thực sự cần thiết.

Mỗi toán tử có độ ưu tiên khác nhau, trong đó `not` được đánh giá trước `and` và `or`.
Bạn có thể dùng dấu ngoặc đơn để ưu tiên đánh giá một phần của biểu thức trước các phần còn lại:

```python
>>> not True and True
False

>>> not (True and False)
True
```

Tất cả các `boolean operators` đều có độ ưu tiên thấp hơn so với các [`comparison operators`][comparisons] của Python, chẳng hạn như `==`, `>`, `<`, `is` và `is not`.


## Ép kiểu và tính truthy

Hàm `bool` ([`bool()`][bool-function]) chuyển đổi bất kỳ đối tượng nào sang giá trị Boolean.
Theo mặc định, mọi đối tượng đều trả về `True` trừ khi được định nghĩa để trả về `False`.

Một vài `built-ins` luôn được coi là `False` theo định nghĩa:

- hai hằng số `None` và `False`
- số không của mọi _kiểu số_ (`int`, `float`, `complex`, `decimal` hoặc `fraction`)
- các _dãy_ và _tập hợp_ rỗng (`str`, `list`, `set`, `tuple`, `dict`, `range(0)`)


```python
>>> bool(None)
False

>>> bool(1)
True

>>> bool(0)
False

>>> bool([1,2,3])
True

>>> bool([])
False

>>> bool({"Pig" : 1, "Cow": 3})
True

>>> bool({})
False
```

Khi một đối tượng được dùng trong _ngữ cảnh boolean_, nó sẽ được đánh giá một cách tự động thành _truthy_ hoặc _falsy_ bằng hàm `bool()`:


```python
>>> a = "is this true?"
>>> b = []

# This will print "True", as a non-empty string is considered a "truthy" value
>>> if a:
...  print("True")

# This will print "False", as an empty list is considered a "falsey" value
>>> if not b:
...   print("False")
```


Các lớp có thể tự định nghĩa cách đối tượng được đánh giá trong ngữ cảnh truthy bằng cách ghi đè và cài đặt method `__bool__()`, và/hoặc method `__len__()`.


## Cách hoạt động của Boolean ở bên dưới

Kiểu `bool` được cài đặt như một _kiểu con_ của _int_.
Điều đó có nghĩa là `True` _bằng về mặt số học_ với `1` và `False` _bằng về mặt số học_ với `0`.
Bạn có thể thấy điều này khi so sánh chúng bằng _toán tử so sánh bằng_:


```python
>>> 1 == True
True

>>> 0 == False
True
```

Tuy nhiên, `bools` **vẫn khác** với `ints`, điều này thể hiện rõ khi so sánh chúng bằng _toán tử định danh_ `is`:


```python
>>> 1 is True
False

>>> 0 is False
False
```

> Lưu ý: từ Python >= 3.8, việc dùng một giá trị literal (như `1`, `''`, `[]` hoặc `{}`) ở _vế trái_ của toán tử `is` sẽ phát sinh cảnh báo.


Việc dùng toán tử so sánh bằng để so sánh một biến boolean với `True` hoặc `False` được xem là một [anti-pattern trong Python][comparing to true in the wrong way].
Thay vào đó, bạn nên dùng toán tử định danh `is`:


```python

>>> flag = True

# Not "Pythonic"
>>> if flag == True:
...    print("This works, but it's not considered Pythonic.")

# A better way
>>> if flag:
...    print("Pythonistas prefer this pattern as more Pythonic.")
```


[Boolean-operators]: https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not
[bool-function]: https://docs.python.org/3/library/functions.html#bool
[bools]: https://docs.python.org/3/library/stdtypes.html#typebool
[comparing to true in the wrong way]: https://docs.quantifiedcode.com/python-anti-patterns/readability/comparison_to_true.html
[comparisons]: https://docs.python.org/3/library/stdtypes.html#comparisons
