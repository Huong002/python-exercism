# Giới thiệu

Python là một ngôn ngữ lập trình [có kiểu động và kiểu mạnh][dynamic typing in python].
Ngôn ngữ này sử dụng cả [duck typing][duck typing] và [gradual typing][gradual typing] thông qua [type hints][type hints].
Python đặt trọng tâm lớn vào khả năng đọc code và (_tương tự Haskell_) sử dụng [thụt lề (*indentation*) có ý nghĩa][significant indentation] để xác định các định nghĩa hàm, method và lớp.

Python do Guido van Rossum sáng tạo và phát hành lần đầu năm 1991.

Các _phong cách_ lập trình mệnh lệnh, khai báo (ví dụ: hướng hàm) và hướng đối tượng đều được hỗ trợ, nhưng bên trong **[mọi thứ trong Python đều là đối tượng][everythings an object]**.

Chúng ta sẽ đào sâu hơn về ý nghĩa của tất cả những điều này khi tiếp tục đi qua các khái niệm trong lộ trình Python.

Khái niệm đầu tiên này (`basics`) giới thiệu 4 tính năng cốt lõi của ngôn ngữ Python:
1. Gán tên (*name assignment*) (_biến và hằng số_),
2. Hàm (_từ khoá `def` và từ khoá `return`_),
3. Chú thích (*comment*), và
4. Docstring.

<br>

## Gán tên (Biến & Hằng số)

Lập trình viên có thể gắn [_tên_][facts-and-myths-about-python-names] (còn gọi là _biến_) vào bất kỳ kiểu đối tượng nào bằng toán tử gán `=`: `<name> = <value>`.
Một tên có thể được gán lại (hoặc gắn lại) với các giá trị khác nhau (các kiểu đối tượng khác nhau) trong suốt vòng đời của nó:


```python
>>> my_first_variable = 1  # <--my_first_variable bound to an integer object of value one.
>>> my_first_variable = 2  # <--my_first_variable re-assigned to integer value 2.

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
```


### Hằng số

Hằng số là các tên chỉ dự định được gán một lần trong chương trình — mặc dù Python sẽ không ngăn việc gán lại.
Dùng `SCREAMING_SNAKE_CASE` là cách báo hiệu cho bất kỳ ai đọc code rằng tên đó **không** nên được gán lại, hoặc giá trị của nó không nên bị thay đổi.
Hằng số nên được định nghĩa ở cấp [module][module] (tệp) và thường có thể truy cập từ tất cả các hàm và lớp trong chương trình.



## Hàm

Từ khoá `def` bắt đầu một [định nghĩa hàm][function definition].
Mỗi hàm có thể có không hoặc nhiều [tham số (*parameter*)][parameters] hình thức trong cặp ngoặc đơn `()`, theo sau là dấu hai chấm `:`.
Các câu lệnh (*statement*) cho phần _thân_ của hàm bắt đầu ở dòng ngay sau `def` và phải được _thụt lề trong một khối_.


```python
# The body of this function is indented by 2 spaces & prints the sum of the numbers.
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


Các hàm trả về giá trị hoặc đối tượng một cách _tường minh_ thông qua từ khoá [`return`][return]:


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


Các hàm không có biểu thức (*expression*) _tường minh_ theo sau `return` sẽ _ngầm định_ trả về đối tượng [`None`][none].
Chi tiết về `None` sẽ được đề cập trong một khái niệm sau.
Trong phạm vi bài tập và giải thích này, `None` là giá trị giữ chỗ đại diện cho không có gì, hoặc null:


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

Các hàm bỏ qua `return` cũng sẽ _ngầm định_ trả về đối tượng [`None`][none].
Điều này có nghĩa là nếu bạn không dùng `return` trong một hàm, Python sẽ thay bạn trả về đối tượng `None`.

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


## Chú thích

[Chú thích][comments] trong Python bắt đầu bằng ký tự `#` không nằm trong chuỗi (*string*), và kết thúc ở cuối dòng.
Khác với nhiều ngôn ngữ lập trình khác, Python **không hỗ trợ** dấu chú thích nhiều dòng.
Mỗi dòng của một khối chú thích đều phải bắt đầu bằng ký tự `#`.


## Docstring

Câu lệnh đầu tiên trong thân hàm có thể tuỳ chọn là một [_docstring_][docstring], dùng để tóm tắt ngắn gọn mục đích của hàm hoặc đối tượng.
Docstring được các công cụ tạo tài liệu tự động như [Sphinx][sphinx] đọc và được trả về khi gọi attribute đặc biệt `.__doc__` trên tên hàm, method hoặc lớp.
Các quy ước chung cho docstring được trình bày trong [PEP257][pep257], nhưng định dạng cụ thể sẽ khác nhau tuỳ dự án và nhóm.
Docstring được khai báo bằng ba dấu ngoặc kép (""") thụt lề cùng cấp với khối code:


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

Docstring cũng có thể hoạt động như các [unit test gọn nhẹ][doctests], nội dung này sẽ được giới thiệu ở một khái niệm sau.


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
[significant indentation]: https://docs.python.org/3/reference/lexical_analysis.html#indentation
[sphinx]: https://www.sphinx-doc.org/en/master/usage/index.html
[type hints]: https://docs.python.org/3/library/typing.html
