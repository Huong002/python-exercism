# Giới thiệu

Trong Python, [một `enum`][enum-docs] là một tập hợp các tên được gắn với các giá trị `literal`, hoặc hằng số (`constant`) duy nhất.
Các `Enums` được định nghĩa bằng cách thừa kế (*inheritance*) hoặc tạo lớp con từ lớp `Enum`.
Các kiểu `enum` tích hợp sẵn nằm trong module `enum` và lớp `Enum` có thể được import bằng `from enum import Enum`.


```python
from enum import Enum

class Color(Enum):
    RED = 1
    GREEN = 2
```

Lưu ý rằng giá trị của các thành viên trong `enum` có thể là bất kỳ kiểu dữ liệu nào như `str`, `tuple`, `float`, v.v.

```python
class Color(Enum):
    RED = 'red'
    GREEN = 'green'
```

Khi gán cùng một giá trị cho hai thành viên trong một `enum`, thành viên được gán sau sẽ là bí danh (*aliasing*) cho thành viên trước đó.
Không được phép dùng cùng một tên cho hai thành viên khác nhau của một `enum`.

```python
class Color(Enum):
    RED = 1
    GREEN = 2
    ALIAS_OF_RED = 1

Color.ALIAS_OF_RED
#=> <Color.RED: 1>

Color.ALIAS_OF_RED.value
#=> 1
```

Việc lặp qua các thành viên của `enum` có thể thực hiện bằng cú pháp `for member in` tiêu chuẩn:

```python
for member in Color:
    print((member.name, member.value))
#=> (RED, 1)
#=> (GREEN, 2)
```

Các thành viên `Enum` có thể được so sánh bằng toán tử [`is` (_toán tử định danh_)][identity-keyword] hoặc `is not`.
Các toán tử `==` hoặc `!=` (_toán tử bằng nhau_) cũng hoạt động tương tự:

```python
a = Color.RED

a is Color.RED
#=> True

a == Color.RED
#=> True
```

Để truy cập một thành viên `enum` từ một giá trị cho trước, bạn có thể dùng `<EnumName>(<value>)`:

```python
g = Color(2)

g is Color.GREEN
#=> True

g
#=> <Color.GREEN: 2>
```

[enum-docs]: https://docs.python.org/3/library/enum.html
[identity-keyword]: https://www.w3schools.com/python/ref_keyword_is.asp
