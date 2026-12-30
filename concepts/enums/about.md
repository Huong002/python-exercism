# Giới thiệu

Trong Python, [một enum][enum-docs] là một tập hợp các tên duy nhất được gắn với các giá trị **hằng số** duy nhất.
`Enums` được định nghĩa bằng cách thừa kế (*inheritance*) từ một lớp `Enum`.
Các kiểu enum tích hợp sẵn nằm trong module `enum` và bạn có thể import lớp `Enum` bằng `from enum import Enum`.


```python
from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2
```

Lưu ý rằng giá trị của các thành viên trong `enum` có thể thuộc bất kỳ kiểu dữ liệu (*data type*) nào như `str`, `tuple`, `float`, v.v.

```python
class Color(Enum):
    RED = 'red'
    GREEN = 'green'
```

`Enums` cũng có thể được tạo bằng [cú pháp gọi hàm][enum-functional-example].

```python
from enum import Enum

Animal = Enum('Animal', 'ANT BEE CAT DOG')
list(Animal)
#=> [<Animal.ANT: 1>, <Animal.BEE: 2>, <Animal.CAT: 3>, <Animal.DOG: 4>]

Animal.ANT.value
#=> 1
```

Khi gán cùng một giá trị cho hai thành viên trong một `enum`, thành viên được gán sau sẽ là bí danh (*aliasing*) của thành viên trước.
Không được phép dùng cùng một tên cho hai thành viên khác nhau của một `enum`.

```python
class Color(Enum):
    RED = 1
    GREEN = 2
    ALIAS_OF_RED = 1

Color.ALIAS_OF_RED
#=> <Color.RED: 1>
```

Bạn có thể duyệt qua các thành viên của enum bằng cú pháp `for member in` tiêu chuẩn:

```python
for member in Color:
    print((member.name, member.value))
#=> (RED, 1)
#=> (GREEN, 2)

# __members__.items() helps you to loop through alias as well
for member in Color.__members__.items():
    print(member)
#=> ('RED', <Color.RED: 1>)
#=> ('GREEN', <Color.GREEN: 2>)
#=> ('ALIAS_OF_RED', <Color.RED: 1>)
```

Các thành viên `Enum` có thể được so sánh bằng toán tử [`is` (_toán tử đồng nhất_)][identity-keyword] hoặc `is not`.
Các toán tử `==` hoặc `!=` (_toán tử so sánh bằng_) cũng hoạt động tương tự:


```python
a = Color.RED

a is Color.RED
#=> True

a == Color.RED
#=> True
```

Để gán các giá trị số nguyên, [hàm `auto()`][enum-auto-docs] bắt đầu từ `1` và tự động thiết lập các giá trị tiếp theo.

```python
class Shape(Enum):
    CIRCLE = auto()
    SQUARE = auto()
    OVAL = auto()
```

Để không cho phép tạo bí danh (_ngăn chặn các giá trị trùng lặp với tên khác nhau_), bạn có thể sử dụng class [decorator][class-decorator] [`@enum.unique`][enum-unique-decorator].

```python
@enum.unique
class Shape(Enum):
    CIRCLE = 1
    SQUARE = 2
    TRIANGLE = 1
#=> ValueError: duplicate values found in <enum 'Shape'>: TRIANGLE -> CIRCLE
```

Để truy cập một thành viên `enum` dựa trên giá trị cho trước, bạn có thể dùng ký hiệu sau: `<EnumName>(<value>)`.

```python
g = Color(2)

g is Color.GREEN
#=> True

g
#=> <Color.GREEN: 2>
```

Bạn có thể viết một [`Enum` bị giới hạn][restricted-enums] tuỳ chỉnh bằng cách tạo lớp con từ lớp `Enum` kết hợp với bất kỳ mix-in hoặc kiểu dữ liệu nào.
Ví dụ:


```python
class StrEnum(str, Enum):
    pass
```

Việc tạo lớp con từ `Enum` chỉ được phép nếu `enum` đó **không** định nghĩa bất kỳ thành viên nào.
Xem [hướng dẫn sử dụng `enum`][enum-docs] và [sổ tay `enum`][cookbook] để biết thêm chi tiết và giải thích.

[class-decorator]: https://docs.python.org/3/reference/compound_stmts.html#class-definitions
[cookbook]: https://docs.python.org/3/howto/enum.html#enum-cookbook
[enum-auto-docs]: https://docs.python.org/3/library/enum.html#enum.auto
[enum-docs]: https://docs.python.org/3/howto/enum.html#enum-basic-tutorial
[enum-functional-example]: https://docs.python.org/3/library/enum.html
[identity-keyword]: https://www.w3schools.com/python/ref_keyword_is.asp
[restricted-enums]: https://docs.python.org/3/howto/enum.html#restricted-enum-subclassing
[enum-unique-decorator]: https://docs.python.org/3/library/enum.html#enum.unique
