# Giới thiệu

Decorator là các hàm nhận một hàm khác làm đối số (*argument*) với mục đích mở rộng hoặc thay thế hành vi của hàm được truyền vào.
Nếu hàm `A` là một decorator và hàm `B` là đối số của nó, thì hàm `A` sửa đổi, mở rộng hoặc thay thế **hành vi** của hàm `B` mà _không chỉnh sửa_ code của hàm `B`.
Chúng ta nói rằng hàm decorator `A` _bọc_ hàm `B`.
Dù ta nói đến việc "sửa đổi" hành vi, hàm được bọc _không thực sự bị thay đổi_.
Hành vi được thêm vào _xung quanh_ hàm được bọc (_và giá trị nó trả về_), hoặc hành vi của hàm được bọc được _thay thế_ bằng một hành vi khác.

## Decorator là một hàm bậc cao

Một [hàm bậc cao][higher-order functions] là hàm nhận một hoặc nhiều hàm làm đối số và/hoặc trả về một hoặc nhiều hàm.
Một hàm được dùng làm đối số hoặc trả về từ một hàm khác là một [hàm hạng nhất][first-class functions].
Một hàm Python, với tư cách là một [đối tượng khả gọi][callable objects], là hàm hạng nhất có thể được lưu trong một biến hoặc dùng làm đối số, giống như bất kỳ giá trị hay đối tượng nào khác.
Hàm bậc cao và hàm hạng nhất kết hợp với nhau để giúp decorator có thể hoạt động.

## Cách sử dụng decorator

Ký hiệu `@` được đặt ngay trước tên hàm decorator và nằm phía trên hàm cần trang trí hành vi, như sau:

```python
@decorator
def decorated_function():
    pass
```

Một số decorator chấp nhận đối số:

```python
@decorator_with_arg(name="Bob")
def decorated_function2():
    pass
```

Nếu một decorator có định nghĩa đối số mặc định, bạn phải dùng dấu ngoặc đơn trong lời gọi `@decorator()` để decorator hoạt động, giống như khi gọi bất kỳ hàm nào:

```python
@decorator_with_default_arg()
def decorated_function3():
    pass
```

Nếu một decorator nhận đối số _theo vị trí_, việc không truyền đối số sẽ gây ra lỗi tương tự như sau:

```
TypeError: decorator_with_pos_arg() missing 1 required positional argument: 'name'
```

Cú pháp `@decorator` là cú pháp rút gọn (*syntactic sugar*) cho việc gọi _hàm decorator_ và truyền _hàm được bọc_ vào đó làm đối số.
Dưới đây là các ví dụ về những cách khác để gọi decorator:

```python
def function():
    pass

function = decorator(function)


def function2():
    pass

function2 = decorator_with_arg(name="Bob")(function2)


def function3():
    pass

function3 = decorator_with_default_arg()(function3)
```

## Viết một decorator đơn giản

Hầu hết decorator nhằm mục đích _mở rộng_ hoặc _thay thế_ hành vi của một hàm khác, nhưng một số decorator có thể không làm gì ngoài việc trả về chính hàm chúng đang bọc.

Decorator là các hàm nhận ít nhất một đối số — chính là hàm mà chúng đang bọc.
Chúng thường trả về hàm được bọc hoặc kết quả của một biểu thức (*expression*) sử dụng hàm được bọc đó.

Một decorator đơn giản — chỉ trả về hàm được bọc — có thể được viết như sau:
```python
>>> def do_nothing(func):
...     return func
...
... @do_nothing
... def function4():
...     return 4
...
>>> print(function4())
4
```

Một decorator có thể chỉ thêm tác dụng phụ (*side effect*), chẳng hạn như thông tin bổ sung dùng cho việc ghi log:

```python
>>> def my_logger(func):
...     print(f"Entering {func.__name__}")
...     return func
...
... @my_logger
... def my_func():
...     print("Hello")
...
>>> my_func()
Entering my_func
Hello
```

Decorator không trả về chính nó.
Nó có thể trả về các đối số hàm của nó, một hàm khác, hoặc một hay nhiều giá trị thay thế giá trị trả về từ hàm được truyền vào hoặc hàm được bọc.
Nếu decorator trả về một hàm khác, đó thường là một [hàm lồng nhau][inner functions].

## Hàm lồng nhau (Inner Functions)

Một hàm có thể được định nghĩa bên trong một hàm khác.
Hàm lồng nhau như vậy gọi là [hàm bên trong][inner functions] (*inner function*).
Một decorator có thể dùng hàm bên trong để bọc đối số hàm của nó.
Sau đó decorator sẽ trả về hàm bên trong đó.
Hàm bên trong có thể trả về đối số hàm ban đầu.

### Decorator kiểm tra hợp lệ bằng hàm bên trong

Dưới đây là ví dụ về một decorator dùng để kiểm tra hợp lệ dữ liệu:

```python
def my_validator(func):
    def my_wrapper(world):
        print(f"Entering {func.__name__} with {world} argument")
        
        if world == "Pluto":
            print("Pluto is not a planet!")
        else:
            return func(world)
    return my_wrapper

@my_validator
def my_func(planet):
    print(f"Hello, {planet}!")

my_func("World")
#-> Entering my_func with World argument
#-> Hello, World!

my_func("Pluto")
#-> Entering my_func with Pluto argument
#-> Pluto is not a planet!
```

Ở dòng đầu tiên, chúng ta định nghĩa đối số `func` của decorator.
Ở dòng tiếp theo là định nghĩa _hàm bên trong_ của decorator, hàm này bọc đối số `func`.
Vì _hàm bên trong_ bọc đối số `func` của decorator, nó sẽ được truyền cùng đối số mà `func` nhận vào.
Lưu ý rằng hàm bọc không cần phải dùng cùng tên đối số như đã định nghĩa trong `func`.
Hàm gốc dùng `planet` còn decorator dùng `world` — và decorator vẫn hoạt động bình thường.

Hàm bên trong trả về `func` — hoặc nếu `world == "Pluto"` — in ra rằng Pluto không phải là một hành tinh.
Nó cũng có thể được viết để phát sinh một `ValueError` thay thế.
Như vậy, _hàm bên trong_ bọc `func`, rồi trả về `func` hoặc làm điều gì đó thay thế cho việc `func` sẽ làm.
Decorator trả về _hàm bên trong_ của nó.
_Hàm bên trong_ có thể trả về hàm gốc được truyền vào hoặc không.
Tuỳ thuộc vào đoạn code nào được thực thi theo điều kiện trong hàm bọc hoặc _hàm bên trong_, `func` có thể được trả về, một lỗi có thể được phát sinh, hoặc một giá trị cùng kiểu trả về với `func` có thể được trả về.

### Áp dụng decorator cho hàm nhận số lượng đối số tuỳ ý

Bạn có thể viết decorator cho các hàm nhận số lượng đối số tuỳ ý bằng cách sử dụng cú pháp `*args` và `**kwargs`.

Dưới đây là ví dụ về decorator cho một hàm nhận số lượng đối số tuỳ ý:

```python
def double(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs) * 2
    return wrapper

@double
def add(*args):
    return sum(args)

print(add(2, 3, 4))
#-> 18

print(add(2, 3, 4, 5, 6))
#-> 40
```

Cách này giúp nhân đôi giá trị trả về từ hàm đối số.
Nếu muốn nhân ba, nhân bốn, v.v. giá trị trả về, chúng ta có thể thêm tham số (*parameter*) vào chính decorator đó như trình bày ở phần tiếp theo.

### Decorator có tham số riêng

Dưới đây là ví dụ về một decorator có thể cấu hình để nhân giá trị trả về của hàm được bọc lên một số lần tuỳ ý:

```python
def multi(factor=1):
     if factor == 0:
        raise ValueError("factor must not be 0")

     def outer_wrapper(func):
         def inner_wrapper(*args, **kwargs):
             return func(*args, **kwargs) * factor
         return inner_wrapper
     return outer_wrapper

@multi(factor=3)
def add(*args):
    return sum(args)

print(add(2, 3, 4))
#-> 27

print(add(2, 3, 4, 5, 6))
#-> 60
```

Những dòng đầu tiên kiểm tra xem `factor` có khác `0` hay không.
Sau đó hàm bọc ngoài được định nghĩa.
Hàm này có cùng chữ ký (*signature*) như một decorator không có tham số thông thường.
Hàm bọc ngoài chứa một hàm bên trong có cùng chữ ký với hàm gốc.
Hàm bọc trong thực hiện việc nhân giá trị trả về của hàm gốc với đối số truyền vào cho decorator.
Hàm bọc ngoài trả về hàm bọc trong, và decorator trả về hàm bọc ngoài.

Dưới đây là ví dụ về một decorator có tham số để điều khiển việc có kiểm tra đối số truyền vào hàm gốc hay không:

```python
def check_for_pluto(check=True):
    def my_validator(func):
        def my_wrapper(world):
            print(f"Entering {func.__name__} with {world} argument")
            if check and world == "Pluto":
                print("Pluto is not a planet!")
            else:
                return func(world)
        
        return my_wrapper
    return my_validator

@check_for_pluto(check=False)
def my_func(planet):
    print(f"Hello, {planet}!")

my_func("World")
#-> Entering my_func with World argument
#-> Hello, World!

my_func("Pluto")
#-> Entering my_func with Pluto argument
#-> Hello, Pluto!
```

Cách này cho phép dễ dàng bật/tắt việc kiểm tra `Pluto` mà không cần phải sửa đổi `my_func`.

[callable objects]: https://www.pythonmorsels.com/callables/
[first-class functions]: https://www.geeksforgeeks.org/first-class-functions-python/
[higher-order functions]: https://www.geeksforgeeks.org/higher-order-functions-in-python/
[inner functions]: https://www.geeksforgeeks.org/python-inner-functions/
