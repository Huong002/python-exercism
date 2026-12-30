# Giới thiệu

Python là ngôn ngữ lập trình [định kiểu động và định kiểu mạnh][dynamic typing in python].
Ngôn ngữ này hỗ trợ cả [duck typing][duck typing] và [gradual typing][gradual typing] thông qua [type hints][type hints].

Dù Python hỗ trợ nhiều _phong cách_ lập trình khác nhau, ở bên trong **mọi thứ trong Python đều là một [đối tượng][everythings an object]**.
Điều này bao gồm cả số, chuỗi, `list` và thậm chí cả hàm.

Chúng ta sẽ tìm hiểu sâu hơn ý nghĩa của những điều đó khi đi tiếp qua track học này.

Bài tập đầu tiên giới thiệu 4 tính năng cốt lõi của ngôn ngữ Python:
1. Gán tên (*name assignment*) (_biến và hằng số_),
2. Hàm (_từ khoá `def` và từ khoá `return`_),
3. Chú thích (_comments_), và
4. Docstring.

<br>

~~~~exercism/note

Nhìn chung, nội dung, test và công cụ phân tích của track Python tuân thủ các quy ước phong cách được nêu trong [PEP 8](https://www.python.org/dev/peps/pep-0008/) và [PEP 257](https://www.python.org/dev/peps/pep-0257/) cho mã nguồn Python, kèm theo khuyến nghị (rất mạnh) là không đặt tên biến chỉ gồm một chữ cái hoặc đặt tên là ["_"][uses of _ in Python].

Trên track Python, [biến][variables] luôn được viết theo kiểu [`snake_case`][snake case], còn hằng số được viết theo kiểu `SCREAMING_SNAKE_CASE`.

[variables]: https://realpython.com/python-variables/
[snake case]: https://en.wikipedia.org/wiki/Snake_case
[uses of _ in Python]: https://medium.com/better-programming/how-to-use-underscore-properly-in-python-37df5e05ba4c
~~~~

<br>

## Gán tên (Biến & Hằng số)

Bạn có thể gắn [_tên_][facts-and-myths-about-python-names] (còn gọi là _biến_) với bất kỳ kiểu đối tượng nào bằng toán tử gán `=`: `<name> = <value>`.
Một tên có thể được gán lại (hoặc gắn lại) cho những giá trị khác nhau (các kiểu đối tượng khác nhau) trong suốt vòng đời của nó.


```python
>>> my_first_variable = 1  #<-- my_first_variable bound to an integer object of value one.
>>> my_first_variable = 2  #<-- my_first_variable re-assigned to integer value 2.

>>> print(type(my_first_variable))
<class 'int'>

>>> print(my_first_variable)
2

>>> my_first_variable = "Now, I'm a string." #<-- You may re-bind a name to a different object type and value.
>>> print(type(my_first_variable))
<class 'str'>

>>> my_first_variable = 'You can call me "str".' #<-- Strings can be declared using single or double quote marks.
>>> print(my_first_variable)
You can call me "str".
```


### Hằng số

Hằng số là những tên được dự định chỉ gán một lần duy nhất trong chương trình.
Chúng nên được định nghĩa ở cấp [module][module] (file) và thường có thể truy cập từ mọi hàm cũng như lớp trong chương trình.
Việc dùng `SCREAMING_SNAKE_CASE` báo hiệu rằng không nên gán lại tên này hoặc làm biến đổi giá trị của nó.


## Hàm

Từ khoá `def` bắt đầu một [định nghĩa hàm][function definition].
Mỗi hàm có thể có không hoặc nhiều [tham số (*parameter*)][parameters] hình thức nằm trong cặp ngoặc tròn `()`, theo sau là dấu hai chấm `:`.
Các câu lệnh (*statement*) trong phần _thân_ hàm bắt đầu ở dòng ngay sau `def` và phải được _thụt lề (*indentation*) thành một khối_.


```python
# The body of a function is indented by 2 spaces, & prints the sum of the numbers.
def add_two_numbers(number_one, number_two):
  total = number_one + number_two
  print(total)  

>>> add_two_numbers(3, 4)
7


# Inconsistent indentation in your code blocks will raise an error.
>>> def add_three_numbers_misformatted(number_one, number_two, number_three):
...     result = number_one + number_two + number_three   # This was indented by 4 spaces.
...    print(result)     #this was only indented by 3 spaces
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
>>> def add_two_numbers(number_one, number_two):
        return number_one + number_two   


# Calling the function in the Python shell returns the sum of the numbers.
>>> add_two_numbers(3, 4)
7

# Assigning the function call to a variable and printing it 
# will also return the value.
>>> sum_with_return = add_two_numbers(5, 6)
>>> print(sum_with_return)
11
```


Những hàm không có biểu thức (*expression*) _tường minh_ theo sau `return` sẽ _ngầm định_ trả về đối tượng [`None`][none].
Chi tiết về `None` sẽ được trình bày trong một bài tập sau.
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
# This function omits a return keyword altogether.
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

>>> raise_to_power(3,3) # <--Invoking the function with the arguments 3 and 3.
27


# A mismatch between the number of parameters and the number of arguments will raise an error.
>>> raise_to_power(4,)
...
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: raise_to_power() missing 1 required positional argument: 'power'


# Calling methods or functions in classes and modules.
>>> start_text = "my silly sentence for examples."
>>> str.upper(start_text)  # <--Calling the upper() method from the built-in str class on start_text.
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


Docstring được các công cụ tạo tài liệu tự động như [Sphinx][sphinx] đọc và được trả về khi truy cập attribute đặc biệt `.__doc__` trên tên hàm, method hoặc lớp.
Các quy ước chung cho docstring được trình bày trong [PEP257][pep257], tuy nhiên định dạng cụ thể sẽ khác nhau tuỳ theo từng dự án và nhóm.
Các bài tập khái niệm trên Exercism cố gắng tuân theo phong cách Google đối với mã chưa có type hints.

Docstring cũng có thể hoạt động như các [unit test gọn nhẹ][doctests], và nội dung này sẽ được trình bày trong một bài tập sau.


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
```


[calls]: https://docs.python.org/3/reference/expressions.html#calls
[comments]: https://realpython.com/python-comments-guide/#python-commenting-basics
[docstring]: https://docs.python.org/3/tutorial/controlflow.html#tut-docstrings
[doctests]: https://docs.python.org/3/library/doctest.html
[duck typing]: https://en.wikipedia.org/wiki/Duck_typing
[dynamic typing in python]: https://stackoverflow.com/questions/11328920/is-python-strongly-typed
[everythings an object]: https://docs.python.org/3/reference/datamodel.html
[facts-and-myths-about-python-names]: https://nedbatchelder.com/text/names.html
[function definition]: https://docs.python.org/3/tutorial/controlflow.html#defining-functions
[gradual typing]: https://en.wikipedia.org/wiki/Gradual_typing
[module]: https://docs.python.org/3/tutorial/modules.html
[none]: https://docs.python.org/3/library/constants.html
[parameters]: https://docs.python.org/3/glossary.html#term-parameter
[pep257]: https://www.python.org/dev/peps/pep-0257/
[return]: https://docs.python.org/3/reference/simple_stmts.html#return
[sphinx]: https://www.sphinx-doc.org/en/master/usage/index.html
[type hints]: https://docs.python.org/3/library/typing.html
