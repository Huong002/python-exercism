# basics

Python là ngôn ngữ lập trình [định kiểu động và định kiểu mạnh][dynamic typing in python].
Ngôn ngữ này hỗ trợ cả [duck typing][duck typing] và [gradual typing][gradual typing] thông qua [type hints][type hints].
Các _phong cách_ lập trình mệnh lệnh, khai báo (ví dụ: hàm) và hướng đối tượng đều được hỗ trợ, nhưng ở bên trong **[mọi thứ trong Python đều là một đối tượng][everythings an object]**.

Python đặc biệt chú trọng đến tính dễ đọc của mã nguồn và (_tương tự như Haskell_) sử dụng [thụt lề (*indentation*) có ý nghĩa][significant indentation] để đánh dấu phần định nghĩa hàm, method và lớp.

Python được Guido van Rossum tạo ra và phát hành lần đầu vào năm 1991.
Tổ chức [Python Software Foundation][psf] quản lý, điều phối tài nguyên cho quá trình phát triển Python và CPython, đồng thời tiếp nhận các đề xuất thay đổi ngôn ngữ từ các [thành viên][psf membership] trong cộng đồng thông qua [Python Enhancement Proposals hay PEPs][peps].


Tài liệu đầy đủ cho phiên bản hiện tại có tại [docs.python.org][python docs].

- [Hướng dẫn Python (Python Tutorial)][python tutorial]
- [Tham chiếu thư viện Python (Python Library Reference)][python library reference]
- [Tham chiếu ngôn ngữ Python (Python Language Reference)][python language reference]
- [Các bài viết hướng dẫn Python (Python HOW TOs)][python how tos]
- [Câu hỏi thường gặp về Python (Python FAQs)][python faqs]
- [Bảng thuật ngữ Python (Python Glossary of Terms)][python glossary of terms]

<br>

Khái niệm đầu tiên này giới thiệu 4 tính năng cốt lõi của ngôn ngữ Python:
1. Gán tên (*name assignment*) (_biến và hằng số_),
2. Hàm (_từ khoá `def` và từ khoá `return`_),
3. Chú thích (_comments_), và
4. Docstring.



~~~~exercism/note

Nhìn chung, nội dung, test và công cụ phân tích của track Python tuân thủ các quy ước phong cách được nêu trong [PEP 8](https://www.python.org/dev/peps/pep-0008/) và [PEP 257](https://www.python.org/dev/peps/pep-0257/) cho mã nguồn Python, kèm theo khuyến nghị (rất mạnh) là không đặt tên biến chỉ gồm một chữ cái.

Tài liệu [zen of Python (PEP 20)][the zen of python] và [What is Pythonic?][what is pythonic] trình bày thêm các triết lý thiết kế bổ sung.

Trên track Python, [biến][variables] luôn được viết theo kiểu [`snake_case`][snake case], còn hằng số được viết theo kiểu `SCREAMING_SNAKE_CASE`.


[snake case]: https://en.wikipedia.org/wiki/Snake_case
[the zen of python]: https://www.python.org/dev/peps/pep-0020/
[variables]: https://realpython.com/python-variables/
[what is pythonic]: https://blog.startifact.com/posts/older/what-is-pythonic.html
~~~~


## Gán tên (Biến & Hằng số)

Trong Python, không có từ khoá riêng để tạo biến hoặc hằng số.
Thay vào đó, bạn có thể gắn [_tên_][facts-and-myths-about-python-names] (còn gọi là _biến_) với bất kỳ kiểu đối tượng nào bằng toán tử gán `=`: `<name> = <value>`.
Một tên có thể được gán lại (hoặc gắn lại) cho những giá trị khác nhau (các kiểu đối tượng khác nhau) trong suốt vòng đời của nó.

Ví dụ, `my_first_variable` có thể được gán lại nhiều lần bằng `=`, và có thể tham chiếu tới những kiểu đối tượng khác nhau sau mỗi lần gán lại:


```python
>>> my_first_variable = 1  # my_first_variable bound to an integer object of value one.
>>> my_first_variable = 2  # my_first_variable re-assigned to integer value 2.

>>> print(type(my_first_variable))
<class 'int'>

>>> print(my_first_variable)
2

>>> my_first_variable = "Now, I'm a string." # <--You may re-bind a name to a different object type and value.
>>> print(type(my_first_variable))
<class 'str'>

>>> my_first_variable = 'You can call me "str".' # <--Strings can be declared using single or double quote marks.
>>> print(my_first_variable)
You can call me "str".

>>> import collections
>>> my_first_variable = collections.Counter([1,1,2,3,3,3,4,5,6,7]) # <--Now my_first_variable has been re-bound to a Counter object.
>>> print(type(my_first_variable))
<class 'collections.Counter'>

>>> print(my_first_variable)
Counter({3: 3, 1: 2, 2: 1, 4: 1, 5: 1, 6: 1, 7: 1})
```


### Hằng số

Hằng số là những tên được dự định chỉ gán một lần duy nhất trong chương trình.
Chúng nên được định nghĩa ở cấp [module][module] (file) và thường có thể truy cập từ mọi hàm cũng như lớp trong chương trình.
Việc dùng `SCREAMING_SNAKE_CASE` báo hiệu rằng không nên gán lại tên này hoặc làm biến đổi giá trị của nó.


```python
# All caps signal that this is intended as a constant.
MY_FIRST_CONSTANT = 16

# Re-assignment will be allowed by the compiler & interpreter,
# but this is VERY strongly discouraged.
# Please don't do this, it could create problems in your program!
MY_FIRST_CONSTANT = "Some other value"
```


## Hàm

Trong Python, các đơn vị chức năng được đóng gói trong [_hàm_][functions], và bản thân hàm cũng là các [đối tượng][objects] (_mọi thứ lồng nhau [không có điểm dừng][turtles all the way down]_).

Hàm có thể được thực thi độc lập, truyền làm đối số (*argument*) cho hàm khác, lồng vào nhau hoặc gắn với một lớp.
Khi một hàm được gắn với tên [lớp][classes], nó được gọi là [method][method objects].
Các hàm và lớp liên quan (_cùng với các method của chúng_) có thể được nhóm chung trong cùng một file hoặc module, rồi `import` một phần hoặc toàn bộ để dùng trong chương trình khác.

Từ khoá `def` bắt đầu một [định nghĩa hàm][function definition].
Mỗi hàm có thể có không hoặc nhiều [tham số (*parameter*)][parameters] hình thức nằm trong cặp ngoặc tròn `()`, theo sau là dấu hai chấm `:`.
Các câu lệnh (*statement*) trong phần _thân_ hàm bắt đầu ở dòng ngay sau `def` và phải được _thụt lề thành một khối_:


```python
# The body of a function is indented by 2 spaces & prints the sum of the numbers.
def add_two_numbers(number_one, number_two):
  total = number_one + number_two
  print(total)  

>>> add_two_numbers(3, 4)
7


# Inconsistent indentation in your code blocks will raise an error.
>>> def add_three_numbers_misformatted(number_one, number_two, number_three):
...     result = number_one + number_two + number_three   # This was indented by 4 spaces.
...    print(result)     # <--This was only indented by 3 spaces.
...
...
  File "<stdin>", line 3
    print(result)
    ^
IndentationError: unindent does not match any outer indentation level
```


Hàm trả về một giá trị hoặc đối tượng một cách _tường minh_ thông qua từ khoá [`return`][return]:


```python
# Function definition on first line, explicit return used on final line.
def add_two_numbers(number_one, number_two):
  return number_one + number_two   


# Calling the function in the Python shell returns the sum of the numbers.
>>> add_two_numbers(3, 4)
7

# Assigning the function call to a variable and printing 
# the variable will also return the value.
>>> sum_with_return = add_two_numbers(5, 6)
>>> print(sum_with_return)
11
```

Những hàm không có biểu thức (*expression*) _tường minh_ theo sau `return` sẽ _ngầm định_ trả về đối tượng [`None`][none].
Chi tiết về `None` sẽ được trình bày trong một khái niệm sau.
Trong phạm vi bài tập và phần giải thích này, `None` là giá trị giữ chỗ đại diện cho không có gì, hay rỗng (null):


```python

# This function will return `None`
def square_a_number(number):
    square = number * number
    return # <-- note that this return is not followed by an expression

# Calling the function in the Python shell appears 
# to not return anything at all.
>>> square_a_number(2)
>>>


# Using print() with the function call shows that 
# the function is actually returning the **None** object.
>>> print(square_a_number(2))
None
```

Những hàm bỏ qua `return` cũng sẽ _ngầm định_ trả về đối tượng [`None`][none].
Điều này có nghĩa là nếu bạn không dùng `return` trong hàm, Python sẽ tự trả về đối tượng `None` cho bạn.

```python

# This function omits a return keyword altogether
def add_two_numbers(number_one, number_two):
  result = number_one + number_two

>>> add_two_numbers(5, 7)
>>> print(add_two_numbers(5, 7))
None

# Assigning the function call to a variable and printing 
# the variable will also show None.
>>> sum_without_return = add_two_numbers(5, 6)
>>> print(sum_without_return)
None
```


### Gọi hàm

Hàm được [_gọi_][calls] bằng tên của nó theo sau bởi `()`.
Ký hiệu dấu chấm (`.`) được dùng để gọi các hàm định nghĩa bên trong một lớp hoặc module.

```python
>>> def raise_to_power(number, power):
...     return number ** power
...

>>> raise_to_power(3,3) # Invoking the function with the arguments 3 and 3.
27


# A mis-match between the number of parameters and the number of arguments will raise an error.
>>> raise_to_power(4,)
...
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: raise_to_power() missing 1 required positional argument: 'power'


# Calling methods or functions in classes and modules.
>>> start_text = "my silly sentence for examples."
>>> str.upper(start_text)  # <--Calling the upper() method from the built-in str class on start_text.
'MY SILLY SENTENCE FOR EXAMPLES.'

# Because a string is an instance of the str class, methods can also be called on them "directly".
>>> start_text = "my silly sentence for examples."
>>> start_text.upper()  # <--Calling the upper() method on start_text directly.
'MY SILLY SENTENCE FOR EXAMPLES.'

# Alternatively, we can skip the variable assignment (although this gets messy quick).
>>> "my silly sentence for examples.".upper()
'MY SILLY SENTENCE FOR EXAMPLES.'


# Importing the math module
>>> import math
>>> math.pow(2,4)  # <--Calling the pow() function from the math module.
16.0
```


## Chú thích

[Chú thích][comments] trong Python bắt đầu bằng ký tự `#` không nằm trong chuỗi và kết thúc ở cuối dòng.
Khác với nhiều ngôn ngữ lập trình khác, Python **không hỗ trợ** ký hiệu chú thích nhiều dòng.
Mỗi dòng trong một khối chú thích đều phải bắt đầu bằng ký tự `#`.

Chú thích sẽ bị trình thông dịch (*interpreter*) bỏ qua:


```python
# This is a single line comment.

x = "foo"  # This is an in-line comment.

# This is a multi-line
# comment block over multiple lines --
# these should be used sparingly.
```


## Docstring

Câu lệnh đầu tiên trong thân hàm có thể là một [_docstring_][docstring] để tóm tắt ngắn gọn mục đích của hàm hoặc đối tượng.
Docstring được khai báo bằng cặp ba dấu ngoặc kép (`"""`) và thụt lề cùng cấp với khối mã bên dưới:


```python
# An example from PEP257 of a multi-line docstring
# reformatted to use Google style non-type hinted docstrings.
# Some additional details can be found in the Sphinx documentation:
# https://www.sphinx-doc.org/en/master/usage/extensions/napoleon.html#getting-started

def complex(real=0.0, imag=0.0):
    """Form a complex number.

    Keyword Arguments:
        real (float): The real part of the number (default 0.0)
        imag (float): The imaginary part of the number (default 0.0)
        
    """

    if imag == 0.0 and real == 0.0:
        return complex_zero

```


Docstring được các công cụ tạo tài liệu tự động đọc và được trả về khi truy cập attribute đặc biệt `.__doc__` trên tên hàm, method hoặc lớp.
Bạn nên dùng docstring cho mọi chương trình cần tài liệu hoá bất kể kích thước, và các quy ước cho docstring được trình bày trong [PEP257][pep257].

Docstring cũng có thể hoạt động như các [unit test gọn nhẹ][doctests], có thể được `pytest` đọc và chạy hoặc chạy bằng cách `import` module `doctest`.
Kiểm thử và `doctest` sẽ được trình bày trong một khái niệm sau.


```python
# An example on a user-defined function using a Google style docstring. 
>>> def raise_to_power(number, power):
    """Raise a number to an arbitrary power.

    Parameters:
        number (int): The base number.
        power (int): The power to raise the base number to.
    
    Returns:
        int: The number raised to the specified power.
    
    Takes a number and raises it to the specified power, returning the result.

    """

    return number ** power
...

# Calling the .__doc__ attribute of the function and printing the result.
>>> print(raise_to_power.__doc__)
Raise a number to an arbitrary power.

Parameters:
    number (int): The base number.
    power (int): The power to raise the base number to.

Returns:
    int: The number raised to the specified power.

Takes a number and raises it to the specified power, returning the result.

...

# Printing the __doc__ attribute of the built-in type: str.
>>> print(str.__doc__)
str(object='') -> str
str(bytes_or_buffer[, encoding[, errors]]) -> str

Create a new string object from the given object. If encoding or
errors is specified, then the object must expose a data buffer
that will be decoded using the given encoding and error handler.
Otherwise, returns the result of object.__str__() (if defined)
or repr(object).
encoding defaults to 'utf-8'.
errors defaults to 'strict'.
```


[PEP257]: https://www.python.org/dev/peps/pep-0257/
[calls]: https://docs.python.org/3/reference/expressions.html#calls
[classes]: https://docs.python.org/3/reference/datamodel.html#classes
[comments]: https://realpython.com/python-comments-guide/#python-commenting-basics
[docstring]: https://docs.python.org/3/tutorial/controlflow.html#tut-docstrings
[doctests]: https://docs.python.org/3/library/doctest.html
[duck typing]: https://en.wikipedia.org/wiki/Duck_typing
[dynamic typing in python]: https://stackoverflow.com/questions/11328920/is-python-strongly-typed
[everythings an object]: https://docs.python.org/3/reference/datamodel.html
[facts-and-myths-about-python-names]: https://nedbatchelder.com/text/names.html
[function definition]: https://docs.python.org/3/tutorial/controlflow.html#defining-functions
[functions]: https://docs.python.org/3/reference/compound_stmts.html#function
[gradual typing]: https://en.wikipedia.org/wiki/Gradual_typing
[method objects]: https://docs.python.org/3/c-api/method.html#method-objects
[module]: https://docs.python.org/3/tutorial/modules.html
[none]: https://docs.python.org/3/library/constants.html
[objects]: https://docs.python.org/3/reference/datamodel.html#the-standard-type-hierarchy
[parameters]: https://docs.python.org/3/glossary.html#term-parameter
[peps]: https://www.python.org/dev/peps/
[psf membership]: https://www.python.org/psf/membership/
[psf]: https://www.python.org/psf/
[python docs]: https://docs.python.org/3/
[python faqs]: https://docs.python.org/3/faq/index.html
[python glossary of terms]: https://docs.python.org/3/glossary.html
[python how tos]: https://docs.python.org/3/howto/index.html
[python language reference]: https://docs.python.org/3/reference/index.html
[python library reference]: https://docs.python.org/3/library/index.html
[python tutorial]: https://docs.python.org/3/tutorial/index.html
[return]: https://docs.python.org/3/reference/simple_stmts.html#return
[significant indentation]: https://docs.python.org/3/reference/lexical_analysis.html#indentation
[turtles all the way down]: https://en.wikipedia.org/wiki/Turtles_all_the_way_down
[type hints]: https://docs.python.org/3/library/typing.html
