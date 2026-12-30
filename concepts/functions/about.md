# Giới thiệu

[`function`][function] (hàm) là một khối mã có tổ chức, có thể tái sử dụng và được dùng để thực hiện một tác vụ cụ thể.
`Functions` giúp ứng dụng của bạn có tính mô-đun tốt hơn và mức độ tái sử dụng mã cao.
Cũng như các ngôn ngữ lập trình khác, Python có các [_hàm tích hợp sẵn_][built-in functions] ([`print`][print], [`map`][map], v.v.) luôn sẵn sàng để bạn sử dụng.
Bạn cũng có thể tự định nghĩa các hàm của riêng mình.
Những hàm đó được gọi là [`user-defined functions`][user defined functions] (hàm do người dùng tự định nghĩa).
Hàm có thể thực hiện những tác vụ đơn giản như _in một thông báo ra màn hình console_, hoặc cũng có thể rất phức tạp.

Để thực thi đoạn mã bên trong một hàm, bạn cần gọi hàm đó bằng cách viết tên hàm theo sau là cặp dấu ngoặc đơn [`()`].
Dữ liệu, được gọi là đối số (*argument*) ([`arguments`][arguments]), có thể được truyền vào hàm bằng cách đặt chúng bên trong dấu ngoặc đơn.
Một định nghĩa hàm có thể có không, một hoặc nhiều tham số (*parameter*) ([`parameters`][parameters]).
Tham số xác định những đối số nào mà hàm chấp nhận.
Tham số mô tả _kiểu_ đối số sẽ được truyền vào.
Đối số là _giá trị_ thực tế được truyền khi hàm được gọi.
Hàm có thể thực hiện các tác vụ khác nhau tuỳ thuộc vào đối số được truyền cho từng tham số.

Một hàm cũng có thể trả về một giá trị bằng cách sử dụng từ khoá [`return`][return].
Giá trị được hàm trả về được gọi là `return value`.
Giá trị trả về này được gửi lại cho nơi đã gọi hàm.

<a id="creation"></a>
## Khởi tạo

Trong Python, hàm được tạo bằng từ khoá [`def`][def].
Theo sau từ khoá này là tên hàm và cặp dấu ngoặc đơn [`()`].
Bên trong dấu ngoặc đơn, các tham số được khai báo và phân tách bằng dấu phẩy.
Sau dấu ngoặc đơn đóng, dấu hai chấm (`:`) được dùng để phân tách chữ ký hàm với phần thân hàm.

Phần thân hàm là một khối mã được thực thi khi hàm được gọi.
Phần thân của hàm phải được thụt lề (*indentation*).
Việc thụt lề rất quan trọng vì Python dựa vào đó để biết khối mã kết thúc ở đâu.
Bạn có thể trả về một giá trị từ hàm bằng từ khoá `return`, và nơi gọi hàm có thể sử dụng giá trị đó.

```python
def function_name(parameter1, parameter2, ...):
    # function body
    return parameter1 + parameter2

```

Chúng ta cũng có thể định nghĩa một hàm không có tham số hoặc giá trị trả về nào.

```python
def function_name():
    # function body
    pass

```

Lưu ý rằng hàm bắt buộc phải có phần thân, ngay cả khi phần thân đó không làm gì cả; nếu không, khi chạy chương trình sẽ phát sinh lỗi thụt lề:

```python
>>> def my_bodyless_func():
...      

File ~/temp.py:1
    
    ^
IndentationError: expected an indented block
```

<a id="calling-a-function"></a>
## Gọi hàm

Để gọi một hàm, hãy dùng tên hàm theo sau là cặp dấu ngoặc đơn [`()`].
Các đối số truyền vào hàm được đặt bên trong dấu ngoặc đơn, phân tách bằng dấu phẩy.

Hãy xem xét hàm sau đây:

```python
def greet():
    print("Hello")

```

Hàm trên có thể được gọi bằng cú pháp sau:

```python
>>> greet()
Hello
```

<a id="parameters-and-their-arguments"></a>
## Tham số và đối số

Đối số là các giá trị được truyền vào hàm khi hàm được gọi.
Chúng có thể thuộc bất kỳ kiểu dữ liệu (*data type*) nào, bao gồm cả các hàm hoặc lớp (*class*) khác.

Hãy định nghĩa một hàm `add` để cộng hai số lại với nhau:

```python
def add(first, second):
    print(first + second)

```

Các tham số `first` và `second` xác định những đối số mà hàm `add` sẽ chấp nhận.
(Cần lưu ý rằng hai từ `parameter` và `argument` thường được dùng thay thế cho nhau, dù điều này không hoàn toàn chính xác.)
Khi hàm được gọi, các đối số sẽ được truyền vào hàm.
Chúng ta cần truyền đối số cho cả hai tham số; nếu không, một ngoại lệ (*exception*) [`TypeError`][type-error] sẽ được ném ra.

```python
>>> add(2, 3)
5

# Function can be called multiple times, with different parameters
>>> add(4, 3)
7
>>> add(5, 6)
11

# Passing an incorrect number of parameters will raise a `TypeError`
>>> add(2)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: add() missing 1 required positional argument: 'second'

>>> add(2, 3, 4)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: add() takes 2 positional arguments but 3 were given
```

<a id="return-value"></a>
## Giá trị trả về

Giá trị trả về là giá trị được gửi lại cho nơi đã gọi hàm.
Một `return value` có thể thuộc bất kỳ kiểu dữ liệu nào, bao gồm cả các hàm hoặc lớp khác.
Nơi gọi hàm có thể sử dụng giá trị này để thực hiện các thao tác tiếp theo.
Nếu một hàm không chỉ định rõ ràng một `return value`, trình thông dịch (*interpreter*) Python sẽ trả về giá trị `None`.

Hãy định nghĩa một hàm `add`:

```python
def add(first, second):
    return first + second

```

Chúng ta có thể lưu giá trị trả về vào một biến rồi in nó ra:

```python
>>> result = add(2, 3)
>>> print(result)
5
# Type of result is `int`
>>> type(result)
<class 'int'>

# We can also perform operations on the return value
>>> result * 2
10

# A function without an explicit return value will return `None`
>>> def log(message):
    print(message)

# Hello is printed because of print(message), but return value is `None`
>>> return_value = log("Hello")
Hello
>>> return_value
None
```

Việc sử dụng `return` sẽ thoát khỏi hàm ngay lập tức và trả giá trị về cho nơi gọi.

```python
>>> def show(first, second):
    print(first)
    return first
    print(second)

# second never gets printed, because the function exits after the return statement
>>> show(1, 2)
1
```

<a id="modularity"></a>
## Tính mô-đun

Các chương trình phức tạp có thể được chia nhỏ thành nhiều phần.
Các hàm khác nhau có thể được dùng để thực hiện những tác vụ cụ thể khác nhau.

Giả sử một chương trình phải thực hiện các tác vụ sau:

- Tính diện tích hình tròn
- Tính diện tích hình chữ nhật
- Tính diện tích hình tam giác

Chúng ta có thể chia nhỏ chương trình thành các phần như sau.

```python
def circle_area(radius):
    return 3.14 * radius * radius

def rectangle_area(length, breadth):
    return length * breadth

def triangle_area(base, height):
    return 0.5 * base * height

```

Bây giờ, chúng ta có thể gọi các hàm theo thứ tự mình muốn.

```python
>>> circle_area(2)
12.56
>>> triangle_area(2, 3)
3.0
>>> rectangle_area(2, 3)
6
>>> rectangle_area(1, 2) + circle_area(2) + triangle_area(1, 2)
15.56
```

<a id="scope-of-variables"></a>
## Phạm vi của biến

Nếu một biến (_hoặc tên_) được định nghĩa bên trong một hàm, nó sẽ chỉ có thể truy cập được _bên trong_ scope của hàm đó (_hoặc local namespace_), ngay cả khi bên ngoài scope của hàm cũng có một biến trùng tên.

Các biến được định nghĩa bên ngoài hàm ở _cấp module_ được xem là nằm trong _global namespace_.
Các biến được định nghĩa bên ngoài một hàm nhưng _bên trong_ một hàm hoặc lớp bao ngoài thì nằm trong _nonlocal namespace_.


Python sử dụng [quy tắc LEGB][LEGB Rule] (**L**ocal, **E**nclosing, **G**lobal, **B**uilt-in) để phân giải tên biến khi chương trình chạy:

1. Tra cứu trong **local** namespace (hoặc namespace của _hàm_).
2. Tra cứu trong **enclosing** namespace (hoặc _nonlocal_ namespace) nếu không tìm thấy tên trong local.
3. Tra cứu trong **global** namespace (_cấp module_) nếu không tìm thấy tên trong nonlocal/enclosing.
4. Tra cứu trong **built-in** namespace (_toàn chương trình hoặc toàn Python_) nếu không tìm thấy tên trong global.

Nếu tên vẫn chưa được phân giải, Python sẽ ném ra ngoại lệ `NameError exception`.

```python
# Global namespace.
general_favorite = "apples"


def alices_favorite():
   # Local namespace.  
   favorite = "cherries"
   
   # This works because Python will eventually find general_favorite in the global namespace.
   # Python will find 'print' in the built-in namespace.
   print(f'Alice has always liked {favorite}, but most people like {general_favorite}.')

   
def our_favorite_fruits():
    # Enclosing or nonlocal namespace.
    yours = "peaches"
    
    def my_favorite():
        # Local namespace.
        mine = "pears"
        
        # This works because Python will eventually find 'yours' in the enclosing/nonlocal namespace.
        print(f'My favorite is {mine}, but you like {yours} instead.')
        
        # This works because Python will eventually find 'general_favorite' in the global namespace.
        print(f'Everyone seems to like {general_favorite}')
    
    # This function is in the local namespace of the 'our_favorite_fruits' function.  
    my_favorite()

    
# This will raise NameError: name 'favorite' is not defined, because the variable favorite is local to alices_favorite.
print(favorite)

```

Nếu muốn một tên biến có thể truy cập được từ _bên ngoài_ scope cục bộ của hàm (_hoặc muốn sửa đổi một biến đã được định nghĩa bên ngoài scope của hàm_), chúng ta cần dùng từ khoá [`global`][global] hoặc [`nonlocal`][nonlocal].

Việc dùng từ khoá `global` báo hiệu cho Python bắt đầu tra cứu trong _global namespace_.
Các phép gán cho biến đó sẽ sửa đổi biến _global_, thay vì tạo ra một phiên bản _local_.
Khi `global` được dùng để khai báo một biến, biến đó sẽ được _thêm vào_ global namespace.
Do đó, bạn nên thận trọng khi dùng `global`, vì việc thêm hoặc sửa đổi biến toàn cục có thể ảnh hưởng đến toàn bộ mã nguồn khác đang sử dụng giá trị của nó.

Từ khoá `nonlocal` báo hiệu cho Python tìm kiếm/tạo biến trong _nonlocal hoặc enclosing namespace_.
Nó được dùng khi một hàm được lồng bên trong một hàm hoặc lớp khác, và cần truy cập vào các biến cũng như scope của hàm bên ngoài.


<a id="functions-as-first-class-objects"></a>
## Hàm là đối tượng hạng nhất

Trong Python, hàm có thể được gán cho biến và truyền làm đối số cho các hàm khác.
Chúng có thể được dùng làm giá trị trả về.
Hàm cũng có thể được đặt vào một chuỗi phần tử ([`list`][list], [`tuple`][tuple], v.v.) hoặc làm giá trị trong một [`dict`][dict].
Hàm có thể được sử dụng ở bất kỳ nơi nào mà một đối tượng khác có thể dùng được.
Điều này là do _hàm là [_đối tượng hạng nhất_][first class objects]_.
Vì vậy, chúng mang các attribute đặc biệt, và thậm chí có thể định nghĩa việc đọc và ghi các attribute tuỳ chỉnh của riêng chúng.

```python
# print is a function

# A function can be assigned to a variable.
>>> function_as_variable = print
>>> function_as_variable("Hello")
Hello
>>> type(fake_print)
<class 'builtin_function_or_method'>

# Functions can be passed as an argument to another function.
>>> def check_print(func):
    func("Hello")
>>> check_print(print)
Hello

# Function can be used as an item in a sequence.
>>> my_list = [print, "Hello"]
>>> my_list[0]("Hello")
Hello

# Functions can be used as a value in a dictionary.
>>> my_dict = {"key": print}
>>> my_dict["key"]("Hello")
Hello

# Functions can be returned from a function.
>>> def return_func():
    return print
>>> return_func()("Hello")
Hello
```

Hàm cũng có thể được lồng bên trong các hàm khác.

```python
def outer():
    num = 10
    
    # This is a nested, or "inner" function.
    def inner():
        print(num)
    
    # Outer function calling inner function
    inner()
```

Hàm bên trong có thể truy cập biến `num` được định nghĩa trong hàm bên ngoài.

```python
>>> outer()
10
```


<a id="special-attributes"></a>
## Các attribute đặc biệt

Hàm trong Python có các attribute đặc biệt.
Một số trong đó gồm:

- `__name__`: Tên của hàm
- `__doc__`: docstring của hàm
- `__module__`: module nơi hàm được định nghĩa
- `__globals__`: Dictionary chứa các biến toàn cục trong hàm
- `__code__`: Đối tượng mã chứa các chỉ lệnh của hàm

```python
>>> def add(first, second):
      return first + second

# Function name
>>> print.__name__
'print'
>>> len.__name__
'len'
>>> add.__name__
'add'

# Function documentation
>>> abs.__doc__
'Return the absolute value of the argument.'

# Module
>>> len.__module__
'builtins'
>>> add.__module__
'__main__'
```

Danh sách đầy đủ các attribute của hàm có thể được xem tại [Python DataModel][attributes].

[LEGB Rule]: https://realpython.com/python-scope-legb-rule/
[arguments]: https://www.w3schools.com/python/gloss_python_function_arguments.asp
[attributes]: https://docs.python.org/3/reference/datamodel.html#index-33
[built-in functions]: https://docs.python.org/3/library/functions.html
[def]: https://www.geeksforgeeks.org/python-def-keyword/
[dict]: https://docs.python.org/3/tutorial/datastructures.html#dictionaries
[first class objects]: https://en.wikipedia.org/wiki/First-class_object
[function]: https://docs.python.org/3/glossary.html#term-function
[global]: https://www.programiz.com/python-programming/global-keyword
[list]: https://docs.python.org/3/tutorial/datastructures.html#list-objects
[map]: https://docs.python.org/3/library/functions.html#map
[nonlocal]: https://www.geeksforgeeks.org/python-nonlocal-keyword/
[parameters]: https://www.codecademy.com/learn/flask-introduction-to-python/modules/learn-python3-functions/cheatsheet
[print]: https://docs.python.org/3/library/functions.html#print
[return]: https://www.geeksforgeeks.org/python-return-statement/
[tuple]: https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences
[type-error]: https://docs.python.org/3/library/exceptions.html#TypeError
[user defined functions]: https://en.wikipedia.org/wiki/User-defined_function
