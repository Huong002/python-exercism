# Giới thiệu

Để nắm kiến thức cơ bản về đối số (*argument*) của hàm, hãy xem [khái niệm function][function concept].

## Tên tham số

[Tên tham số (*parameter*)][parameters], giống như tên biến, phải bắt đầu bằng chữ cái hoặc dấu gạch dưới và có thể chứa chữ cái, dấu gạch dưới, hoặc chữ số.
Tên tham số không được chứa khoảng trắng hoặc dấu câu.


## Đối số theo vị trí

Đối số theo vị trí là các giá trị truyền vào hàm theo đúng thứ tự của các tham số liên kết với chúng.
Bạn cũng có thể tuỳ chọn truyền chúng bằng tên tham số:


```python
def concat(greeting, name):
    return f"{greeting}{name}"
 
# Passing data to the function by position.
print(concat("Hello, ", "Judy"))
#->  Hello, Judy

# Passing data to the function using the parameter name.
print(concat(name="Sally", greeting="Hello, "))
#-> Hello, Sally
```

Lời gọi đầu tiên tới `concat` truyền đối số theo vị trí.
Lời gọi thứ hai tới `concat` truyền đối số theo _tên_, cho phép thay đổi thứ tự của chúng.

Lưu ý rằng đối số theo vị trí không thể đứng sau đối số truyền theo tên (_còn gọi là [keyword arguments][keyword-arguments]. **Không** nhầm lẫn với tham số vị trí biến đổi hoặc [**kwargs][kwargs]_).

Tập đối số sau:

```python
>>> print(concat(greeting="Hello, ", "Zed"))
```

sẽ gây ra lỗi này:

```
SyntaxError: positional argument follows keyword argument
```

## Giá trị đối số mặc định

[Giá trị mặc định][default arguments] cho một hoặc nhiều đối số có thể được cung cấp trong danh sách tham số.
Điều này cho phép gọi hàm với _ít_ đối số hơn nếu cần.
Giá trị mặc định có thể được ghi đè bằng cách gọi hàm với các đối số mới thay cho giá trị mặc định:


```python
# Note the default arguments for both greeting and name.
def concat(greeting="Hello, ", name="you"):
    return f"{greeting}{name}"
 
# Function call overriding the defaults
print(concat(name="Jerry", greeting="Hello, "))
#-> Hello, Jerry

# Function call without arguments resulting in the defaults being used.
print(concat())
#-> Hello, you
```

## Đối số từ khoá

Đối số từ khoá sử dụng tên tham số khi truyền đối số vào hàm.
Bạn cũng có thể tuỳ chọn tham chiếu tới chúng theo vị trí:


```python
# Note the default arguments for both greeting and name.
def concat(greeting="Hello, ", name="you"):
    return f"{greeting}{name}"

# Function call using parameter names as argument keywords.
print(concat(name="Jerry", greeting="Hello, "))
#-> Hello, Jerry

# Function call with positional data as arguments.
print(concat("Hello, ", "Isaac"))
#-> Hello, Isaac
```

[default arguments]: https://www.geeksforgeeks.org/default-arguments-in-python/
[function concept]: https://exercism.org/tracks/python/concepts/functions
[keyword-arguments]: https://docs.python.org/3/glossary.html#term-argument
[kwargs]: https://docs.python.org/3/glossary.html#term-parameter
[parameters]: https://www.codecademy.com/learn/flask-introduction-to-python/modules/learn-python3-functions/cheatsheet
