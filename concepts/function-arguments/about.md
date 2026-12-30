# Giới thiệu

Để nắm các kiến thức cơ bản về đối số (*argument*) của hàm, vui lòng xem [khái niệm function][function concept].

## Tên tham số

Tên tham số (*parameter*), giống như tên biến, phải bắt đầu bằng một chữ cái hoặc dấu gạch dưới và có thể chứa các chữ cái, dấu gạch dưới, hoặc chữ số.
Tên tham số không được chứa khoảng trắng hoặc dấu câu.

## Đối số theo vị trí

Đối số theo vị trí (*positional argument*) là các giá trị được truyền vào hàm theo đúng thứ tự của các tham số gắn với chúng.
Bạn cũng có thể tuỳ chọn truyền đối số theo vị trí bằng cách sử dụng tên tham số của chúng:


```python
def concat(greeting, name):
    return f"{greeting}{name}"

# Passing data to the function by position.
print(concat("Hello, ", "Lilly"))
#->  Hello, Lilly

# Passing data to the function using the parameter name.
print(concat(name="Glenn", greeting="Hello, "))
#-> Hello, Glenn
```

Lời gọi hàm `concat` đầu tiên truyền các đối số theo vị trí.
Lời gọi hàm `concat` thứ hai truyền các đối số theo tên, cho phép thay đổi vị trí của chúng.

Lưu ý rằng các đối số theo vị trí không thể đứng sau các đối số được truyền theo tên (_còn gọi là [đối số từ khoá][keyword-arguments], **không** nhầm lẫn với tham số vị trí biến thiên hoặc [**kwargs][kwargs]_).

Tập đối số sau đây:

```python
print(concat(greeting="Hello, ", "Gregor"))
```

Sẽ dẫn đến lỗi này:

```
SyntaxError: positional argument follows keyword argument
```

Bạn có thể bắt buộc chỉ dùng đối số theo vị trí khi gọi hàm bằng cách đặt toán tử `/` trong danh sách tham số:

```python
# Parameters showing a position-only operator. 
def concat(greeting, name, /):
    return f"{greeting}{name}"

print(concat("Hello, ", "Ginnie"))
#-> Hello, Ginnie

# Call to the function using keyword arguments.
print(concat(name="Franklin", greeting="Hello, "))
Traceback (most recent call last):
    print(concat(name="Franklin", greeting="Hello, "))
TypeError: concat() got some positional-only arguments passed as keyword arguments: 'greeting, name'
```

## Đối số từ khoá

Đối số từ khoá (*keyword argument*) sử dụng tên tham số khi gọi hàm.
Bạn cũng có thể tuỳ chọn tham chiếu chúng theo vị trí:

```python
def concat(greeting, name):
    return f"{greeting}{name}"

# Function call using parameter names as argument keywords.
print(concat(name="Eliza", greeting="Hello, "))
#-> Hello, Eliza

# Function call with positional data as arguments.
print(concat("Hello, ", "Tim"))
#-> Hello, Tim
```

Bạn có thể bắt buộc chỉ dùng đối số từ khoá khi gọi hàm bằng cách đặt toán tử `*` trong danh sách tham số:

```python
# Function definition requiring keyword-only arguments.
def concat(*, greeting, name):
    return f"{greeting}{name}"

# Keyword arguments can be in an arbitrary order.
print(concat(name="Kimmie", greeting="Hello, "))
#-> Hello, Kimmie

# Calling the function with positional data raises an error.
print(concat("Hello, ", "Coleen"))
Traceback (most recent call last):
    print(concat("Hello, ", "Coleen"))
TypeError: concat() takes 0 positional arguments but 2 were given
```

## Giá trị đối số mặc định

Bạn có thể cung cấp giá trị mặc định cho một hoặc nhiều đối số ngay trong danh sách tham số.
Điều này cho phép gọi hàm với _ít_ đối số hơn nếu cần.
Bạn có thể ghi đè giá trị mặc định bằng cách gọi hàm với một giá trị đối số mới:

```python
# Function with default argument values.
def concat(greeting, name="you", punctuation="!"):
    return f"{greeting}, {name}{punctuation}"

print(concat("Hello"))
#-> Hello, you!

# Overriding the default values
print(concat("Hello", name="Polly", punctuation="."))
#-> Hello, Polly.
```


## Đối số theo vị trí hoặc từ khoá

Các đối số có thể là theo vị trí hoặc từ khoá nếu không có toán tử `/` hay `*` nào được dùng trong phần định nghĩa tham số.
Ngoài ra, các đối số vị trí-hoặc-từ-khoá có thể được đặt ở giữa các tham số chỉ nhận vị trí ở bên trái và các tham số chỉ nhận từ khoá ở bên phải:

```python
# Position-only argument followed by position-or-keyword, followed by keyword-only.
def concat(greeting, /, name, *, ending):
    return f"{greeting}{name}{ending}"

print(concat("Hello, ", "Mark", ending="!"))
#-> Hello, Mark!

print(concat("Hello, ", name="Rachel", ending="!"))
#-> Hello, Rachel!

print(concat(greeting="Hello, ", name="JoJo", ending="!"))
Traceback (most recent call last):
    print(concat(greeting="Hello, ", name="JoJo", ending="!"))
TypeError: concat() got some positional-only arguments passed as keyword arguments: 'greeting'
```


## `*args`

Các ví dụ code thường sử dụng một định nghĩa hàm tương tự như sau:

```python
def my_function(*args, **kwargs):
    # code snipped
```

`*args` là một tên gồm hai phần đại diện cho một `tuple` chứa số lượng không xác định các đối số theo vị trí riêng lẻ, còn được gọi là [đối số biến thiên (`variadic argument`)][variadic argument].
`args` là tên được đặt cho `tuple` chứa các đối số đó, nhưng nó có thể là bất kỳ tên Python hợp lệ nào khác, chẳng hạn như `my_args`, `arguments`, v.v.
`*` là toán tử chuyển đổi nhóm các đối số riêng lẻ đó thành một [`tuple`][tuple].

~~~~exercism/note
Nếu bạn từng thực hiện [unpacking một tuple][unpack-a-tuple], bạn có thể thấy dấu `*` trong `*args` hơi khó hiểu.
Trong phần định nghĩa _tham số_, thay vì giải nén một tuple, dấu `*` chuyển đổi một hoặc nhiều đối số theo vị trí _thành_ một tuple.

Chúng ta nói rằng toán tử `*` bị [_nạp chồng_ (*overloaded*)][overloading], vì nó có hành vi khác nhau trong các ngữ cảnh khác nhau.
Chẳng hạn, `*` được dùng cho phép nhân, được dùng cho unpacking, và được dùng để định nghĩa số lượng tham số theo vị trí tuỳ ý.

[overloading]: https://therenegadecoder.com/code/abusing-pythons-operator-overloading-feature/
[unpack-a-tuple]: https://www.geeksforgeeks.org/unpacking-a-tuple-in-python/
~~~~

Vì có thể duyệt qua một `tuple`, `args` có thể được truyền vào bất kỳ hàm nào khác nhận đối tượng khả lặp (*iterable*).
Dù `*args` thường đứng cạnh `**kwargs`, điều này không bắt buộc:


```python
def add(*args):
    # args is passed to the sum function, which iterates over it.
    return sum(args)

print(add(1, 2, 3))
#-> 6
```

Nếu `*args` đứng sau một hoặc nhiều đối số theo vị trí, thì `*args` sẽ chứa phần còn lại sau các đối số theo vị trí đó:


```python
def add(first, *args):
    # first will be 1, leaving the values 2 and 3 in *args
    return first + sum(args)

print(add(1, 2, 3))
#-> 6
```

Nếu một hoặc nhiều [đối số mặc định][default arguments] được định nghĩa sau `*args`, chúng tách biệt với các giá trị trong `*args`:


```python

def add(first, *args, last=0):
    return first + sum(args) + last
 
print(add(1, 2, 3))
#-> 6

print(add(1, 2, 3, last=4))
#-> 10

# This uses the unpacking operator * to separate the list elements into positional arguments.
# It does not have the same behavior as the * (packing) in *args.
print(add(*[1, 2, 3]))
#-> 6
```

Lưu ý rằng khi một đối số đã nằm bên trong một `iterable` (_chẳng hạn như `tuple` hoặc `list`_), nó cần được [_unpacking_][unpacking-and-multiple-assignment] trước khi truyền vào một hàm nhận số lượng tuỳ ý các đối số riêng lẻ.
Điều này được thực hiện bằng `*`, tức là [toán tử unpacking][unpacking operator].

`*` trong ngữ cảnh này sẽ _giải nén_ container thành các phần tử riêng lẻ, sau đó chúng lại được `*args` chuyển thành một `tuple`.
Khi chỉ có các đối số theo vị trí, thao tác unpacking phải tạo ra số lượng đối số bằng đúng số lượng tham số chính thức đã được định nghĩa.

Nếu không giải nén danh sách được truyền vào `add`, chương trình sẽ báo lỗi:

```python
def add(first, *args, last=0):
    return first + sum(args) + last

print(add([1, 2, 3]))
Traceback (most recent call last):
    print(add([1, 2, 3]))
    return first + sum(args) + last
TypeError: can only concatenate list (not "int") to list
```


## `**kwargs`

`**kwargs` là một tên gồm hai phần đại diện cho số lượng không xác định các đối số [cặp khoá-giá trị][key-value] riêng lẻ.
`kwargs` là tên của nhóm đối số và có thể là bất kỳ tên nào khác, chẳng hạn như `my_args`, `arguments`, v.v.
`**` chuyển đổi nhóm các đối số được đặt tên thành một [`dictionary`][dictionary] gồm các cặp `{argument name: argument value}`.

Vì có thể duyệt qua một từ điển, `kwargs` có thể được truyền vào bất kỳ hàm nào khác nhận một đối tượng khả lặp.
Dù `**kwargs` thường đứng cạnh `*args`, điều này không bắt buộc:


```python
def add(**kwargs):
    return sum(kwargs.values())

print(add(one=1, two=2, three=3))
#-> 6
```

Lưu ý rằng method `dict.values()` được gọi để duyệt qua các `values` của từ điển `kwargs`.
Khi duyệt qua một từ điển, mặc định Python sẽ lặp qua các _`keys`_, vì vậy cần chỉ rõ `dict.values()`:

```python
def concat(**kwargs):
    # Join concatenates the tuples from `kwargs.items()`
    return " ".join((str(item) for item in kwargs.items()))

print(concat(one=1, two=2, three=3))
#-> ('one', 1) ('two', 2) ('three', 3)
```

[default arguments]: https://www.geeksforgeeks.org/default-arguments-in-python/
[dictionary]: https://exercism.org/tracks/python/concepts/dicts
[function concept]: https://exercism.org/tracks/python/concepts/functions
[key-value]: https://www.pythontutorial.net/python-basics/python-dictionary/
[tuple]: https://www.w3schools.com/python/python_tuples.asp
[unpacking operator]: https://docs.python.org/3/tutorial/controlflow.html#unpacking-argument-lists
[unpacking-and-multiple-assignment]: https://exercism.org/tracks/python/concepts/unpacking-and-multiple-assignment
[variadic argument]: https://en.wikipedia.org/wiki/Variadic_function
[keyword-arguments]: https://docs.python.org/3/glossary.html#term-argument
[kwargs]: https://docs.python.org/3/glossary.html#term-parameter
