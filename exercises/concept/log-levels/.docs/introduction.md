# Giới thiệu

Trong Python, [một enum](https://docs.python.org/3/library/enum.html) là một tập hợp các tên được gắn với những giá trị `literal` hoặc hằng số (`constant`) duy nhất.
Enum được định nghĩa bằng cách thừa kế (*inheritance*) lớp `Enum`.
Các kiểu enum dựng sẵn nằm trong module `enum` và lớp `Enum` có thể được import bằng câu lệnh `from enum import Enum`.

```python
class Color(Enum):
    RED = 1
    GREEN = 2
```

Lưu ý rằng giá trị của các thành viên trong enum có thể thuộc bất kỳ kiểu dữ liệu (*data type*) nào như `str`, `tuple`, `float`, v.v.

```python
class Color(Enum):
    RED = 'red'
    GREEN = 'green'
```

Khi gán cùng một giá trị cho hai thành viên trong enum, thành viên được gán sau sẽ trở thành bí danh (*alias*) của thành viên trước đó.
Không được phép dùng cùng một tên cho hai thành viên trong một enum.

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

Bạn có thể duyệt qua các thành viên của enum bằng cú pháp `for member in` tiêu chuẩn:

```python
for member in Color:
    print((member.name, member.value))
#=> (RED, 1)
#=> (GREEN, 2)
```

Các thành viên enum có thể được so sánh bằng [`is` (_toán tử định danh_)](https://www.w3schools.com/python/ref_keyword_is.asp) hoặc `is not`.
Hai toán tử `==` và `!=` (_toán tử so sánh bằng_) cũng hoạt động tương tự.

```python
a = Color.RED

a is Color.RED
#=> True

a == Color.RED
#=> True
```

Để truy cập một thành viên enum từ một giá trị cho trước, bạn có thể dùng `EnumName(value)`:

```python
g = Color(2)

g is Color.GREEN
#=> True

g
#=> <Color.GREEN: 2>
```
