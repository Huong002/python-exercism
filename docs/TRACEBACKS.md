<a id="reading-and-troubleshooting-stack-traces-in-python"></a>
# Đọc và gỡ lỗi Stack Trace trong Python

<a id="frame-object"></a>
## Frame Object

Khi một hàm được gọi, một frame object sẽ được tạo ra để lưu giữ các biến cục bộ và các đối số (*argument*) truyền vào hàm đó.
Khi hàm kết thúc và trả về giá trị, frame object này sẽ bị huỷ.
Khi hàm `first` được gọi bên trong hàm `second`, các giá trị của hàm `first` được đưa vào một frame object, rồi frame object này được đặt lên trên frame object của hàm `second` trong call stack.

<a id="call-stack"></a>
## Call Stack

Call stack là tập hợp các frame object của tất cả các hàm đang hoạt động tại một thời điểm.
Nếu hàm `apple` gọi hàm `orange` và hàm `orange` gọi hàm `banana`, thì frame object của cả ba hàm (_`apple`, `orange`, và `banana`_) đều sẽ nằm trên call stack.
Khi hàm `banana` trả về, frame object của nó sẽ được lấy ra khỏi call stack và chỉ còn lại frame object của hai hàm `apple` và `orange`.

<a id="traceback"></a>
## Traceback

Traceback là bản báo cáo về tất cả các frame object đang nằm trên call stack tại một thời điểm cụ thể.
Khi chương trình Python gặp một ngoại lệ (*exception*) chưa được xử lý, nó sẽ tự động in ra thông báo ngoại lệ kèm theo một traceback.
Traceback sẽ chỉ ra nơi ngoại lệ được ném ra và chuỗi các hàm đã được gọi dẫn đến ngoại lệ đó.

<a id="how-to-read-a-traceback"></a>
## Cách đọc traceback

`ValueError` là một ngoại lệ phổ biến.

Dưới đây là ví dụ về một `ValueError` xảy ra khi cố gán giá trị vào hai biến ở vế trái nhưng chỉ có một giá trị ở vế phải:

```python
>>> first, second = [1]
Traceback (most recent call last):
File <stdin>, line 1, in <module>
    first, second = [1]
ValueError: not enough values to unpack (expected 2, got 1)

```

Các traceback được sắp xếp với lời gọi gần nhất nằm ở cuối chuỗi, vì vậy nơi bắt đầu đọc là ở dòng dưới cùng.
Bằng cách đọc ngược từ dòng cuối lên trên, chúng ta có thể thấy lỗi đã xảy ra như thế nào:

```python
# Code with an error input into the Python REPL.
>>> def saddle_points(matrix):              # <-- <python-input-1>
...     if not matrix:
...         return []
...     if any(len(row) != len(matrix[0]) for row in matrix):
...         raise ValueError("irregular matrix")
...     else:
...         row_maxima = {
...             (index, eindex, element)
...             for index, row in enumerate(matrix, start=1)
...             for index, element in       # <-- index should be "eindex"
...             enumerate(row, start=1)
...             if max(row) == element
...         }
...         column_minima = {
...             (eindex, index, element)
...             for index, col in enumerate(zip(*matrix), start=1)
...             for eindex, element in enumerate(col, start=1)
...             if min(col) == element
...         }
...         return [{'row': item[0], 'column': item[1]} for item in row_maxima & column_minima]

>>> saddle_points([[9, 8, 7], [5, 3, 2], [6, 6, 7]]) # <-- <python-input-2>


# Stack trace after calling the function with the error
Traceback (most recent call last):
  File "<python-input-2>", line 1, in <module>
    saddle_points([[9, 8, 7], [5, 3, 2], [6, 6, 7]]) # <-- This can't run due to the error.
    ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "<python-input-1>", line 9, in saddle_points # <-- place where the error is in the code.
    row_maxima = {(index, eindex, element) for index, row in
                          ^^^^^^
NameError: name 'eindex' is not defined # <-- type of error (because of the typo, there is no eindex to iterate over).
```

Đọc ngược từ dưới lên, chúng ta thấy lời gọi nơi ngoại lệ xảy ra nằm ở dòng 9 trong hàm `saddle_points`.
Chúng ta đến được dòng đó thông qua lời gọi `saddle_points([[9, 8, 7], [5, 3, 2], [6, 6, 7]])`, được diễn giải là "line 1" của `<python-input-2>` — tức là dòng `>>>` thứ hai (_`<python-input-1>` là phần định nghĩa hàm `saddle_points` trong REPL._).

<a id="common-exceptions"></a>
## Các ngoại lệ phổ biến

Python định nghĩa hơn 60 [lớp ngoại lệ có sẵn][exception-hierarchy].
Dưới đây là tổng quan ngắn gọn về một số ngoại lệ thường gặp và ý nghĩa của chúng.

### `SyntaxError`

Python ném ra `SyntaxError` khi không thể hiểu được mã nguồn do cú pháp không hợp lệ.
Ví dụ, có thể bạn đã mở một dấu ngoặc đơn nhưng thiếu dấu ngoặc đóng tương ứng.


<details>
<summary>Nhấn vào đây để xem ví dụ mã nguồn.</summary>


Khi chạy đoạn mã này:

```python
def distance(strand_a, strand_b):
    if len(strand_a) != len(strand_b):
        raise ValueError("Strands must be of equal length." # <-- This line is missing its closing parenthesis.
```

sẽ tạo ra một stack trace tương tự như sau khi các bài test được chạy trên trang web (_hãy chú ý thông báo ở dòng cuối cùng_):

```
  .usr.local.lib.python3.15.site-packages._pytest.python.py:528: in importtestmodule
    mod = import_path(
.usr.local.lib.python3.15.site-packages._pytest.pathlib.py:640: in import_path
    importlib.import_module(module_name)
.usr.local.lib.python3.15.importlib.__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
<frozen importlib._bootstrap>:1389: in _gcd_import
    ???
<frozen importlib._bootstrap>:1353: in _find_and_load
    ???
<frozen importlib._bootstrap>:1249: in _find_and_load_unlocked
    ???
<frozen importlib._bootstrap>:857: in _load_unlocked
    ???
.usr.local.lib.python3.15.site-packages._pytest.assertion.rewrite.py:185: in exec_module
    exec(co, module.__dict__)
.mnt.exercism-iteration.hamming_test.py:7: in <module> # <-- Actual error starts here. The text above is the code blocked by the error.
    from hamming import (
E     File ".mnt.exercism-iteration.hamming.py", line 10 # <-- Line where the error happened.
E       raise ValueError("Strands must be of equal length."
E                       ^
E   SyntaxError: '(' was never closed # <-- Type of error.
```


</details>


### `AssertionError`

Python ném ra `AssertionError` khi một câu lệnh (*statement*) [`assert`][assert] thất bại.
`assert` [không nên được dùng để kiểm tra dữ liệu đầu vào][uses-and-abuses-of-assert].

<details>
<summary>Nhấn vào đây để xem ví dụ mã nguồn.</summary>


Khi chạy đoạn mã này:

```python
def distance(strand_a, strand_b):
    assert len(strand_a) == len(strand_b) # <-- This raises an AssertionError. "assert" should not be used like this.


distance("ab", "abc")
```

sẽ tạo ra một stack trace tương tự như sau (_hãy chú ý thông báo ở dòng cuối cùng_):

```
Traceback (most recent call last):
  File "<python-input-0>", line 5, in <module> # <-- Call that caused the error.
    distance("ab", "abc")
    ~~~~~~~~^^^^^^^^^^^^^
  File "<python-input-0>", line 2, in distance # <-- Line where the error occured
    assert len(strand_a) == len(strand_b)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError # <-- The error (raised by the incorrect line).
```


</details>

Để tìm hiểu chi tiết hơn về `assert`, [hướng dẫn assert][assert-tutorial] này khá hữu ích.


### `AttributeError`

`AttributeError` được ném ra khi mã nguồn (hoặc một unit test) cố truy cập `attribute` của một `objec`t nhưng `object` đó không có `attribute` tương ứng.
Ví dụ, `AttributeError` sẽ xảy ra nếu một unit test kỳ vọng một `object` Robot có `attribute` direction, nhưng khi cố truy cập `robot.direction` thì nó không tồn tại.

Lỗi này cũng có thể chỉ ra một lỗi gõ nhầm, chẳng hạn như dùng `"Hello".lowercase()` trong khi cú pháp đúng là `"Hello".lower()`.
`"Hello".lowercase()` sẽ ném ra `AttributeError: 'str' object has no attribute 'lowercase'`.


<details>
<summary>Nhấn vào đây để xem ví dụ lớp Robot.</summary>


Khi chạy đoạn mã này:

```python
class Robot:
    def __init__(): # <-- Note that there is no self.direction listed in this method.
        self.position = (0, 0) 
        self.orientation = 'SW'

robby = Robot()
robby.direction
```

sẽ tạo ra một stack trace tương tự như sau (_hãy chú ý thông báo ở dòng cuối cùng_):

```
Traceback (most recent call last):
  File "<python-input-1>", line 12, in <module>
    robby.direction
AttributeError: type object 'Robot' has no attribute 'direction'
```


</details>


<details>
<summary>Nhấn vào đây để xem ví dụ về chuỗi.</summary>


Khi chạy đoạn mã này:

```python
def distance(strand_a, strand_b):
    if strand_a.lowercase() == strand_b:
        return 0


distance("ab", "abc")
```

sẽ tạo ra một stack trace tương tự như sau (_hãy chú ý thông báo ở dòng cuối cùng_):

```
    def distance(strand_a, strand_b):
>       if strand_a.lowercase() == strand_b:
E       AttributeError: 'str' object has no attribute 'lowercase'
```


</details>



### `ImportError`

`ImportError` được ném ra khi mã nguồn cố import thứ gì đó nhưng Python không thể thực hiện được.
Ví dụ, một unit test cho `acronym` thực hiện `from acronym import abbreviate`, nhưng tệp lời giải `acronym.py` lại viết sai tên hàm thành "abreviate".


<details>
<summary>Nhấn vào đây để xem ví dụ mã nguồn.</summary>

```python
def abreviate(to_abbreviate): # <-- Misspelled function name.  The tests are looking for "abbreviate".
    phrase = to_abbreviate.replace("_", " ").replace("-", " ").upper().split()
    acronym = reduce(lambda start, word: start + word[0], phrase, "") 
    
    return acronym
```


Nếu chạy tệp `acronym.py` trên trang web với tên hàm không đúng, bạn sẽ gặp lỗi sau (_hãy chú ý thông báo ở dòng cuối cùng_):

```text
We received the following error when we ran your code:

 ImportError while importing test module '.mnt.exercism-iteration.acronym_test.py'.
Hint: make sure your test modules.packages have valid Python names.
Traceback:
.usr.local.lib.python3.15.importlib.__init__.py:88: in import_module
    return _bootstrap._gcd_import(name[level:], package, level)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
.mnt.exercism-iteration.acronym_test.py:7: in <module>
    from acronym import (
E   ImportError: cannot import name 'abbreviate' from 'acronym' (.mnt.exercism-iteration.acronym.py). Did you mean: 'abreviate'?
```


</details>


### `IndexError`

Python ném ra `IndexError` khi một chỉ số không hợp lệ được dùng để tra cứu giá trị trong một dãy (sequence).
Lỗi này thường cho thấy chỉ số không được tính toán đúng và hay gặp ở lỗi lệch một đơn vị (off-by-one error).


<details>
<summary>Nhấn vào đây để xem ví dụ mã nguồn.</summary>


Xét đoạn mã sau:

```python
def distance(strand_a, strand_b):
    same = 0
    for number in range(len(strand_a)):
        if strand_a[number] == strand_b[number]:
            same += 1
    return same


distance("abc", "ab")  # <-- Note the first strand is longer than the second strand.
```


Khi chạy đoạn mã đó, kết quả sẽ là một lỗi tương tự như sau (_hãy chú ý dòng cuối cùng_):


```
Traceback (most recent call last):
  File "<python-input-2>", line 9, in <module>
    distance("abc", "ab")  # <-- Note the first strand is longer than the second strand.
    ~~~~~~~~^^^^^^^^^^^^^
  File "<python-input-2>", line 4, in distance
    if strand_a[number] == strand_b[number]:
                           ~~~~~~~~^^^^^^^^
IndexError: string index out of range # <-- Strand b doesn't have an index 2.
```


</details>


### `KeyError`

Tương tự như `IndexError`, ngoại lệ này được ném ra khi bạn dùng một khoá để tra cứu giá trị trong `dict` nhưng khoá đó không tồn tại trong `dict`.


<details>
<summary>Nhấn vào đây để xem ví dụ mã nguồn.</summary>


Xét đoạn mã sau.

```python
def to_rna(dna_letter):
    translation = {"G": "C", "C": "G", "A": "U", "T": "A"}
    return translation[dna_letter]


print(to_rna("Q"))  # <-- Note, "Q" is not in the translation dictionary.
```


Khi chạy đoạn mã đó, kết quả sẽ là một lỗi tương tự như sau (_hãy chú ý dòng cuối cùng_):


```
Traceback (most recent call last):
  File "<python-input-3>", line 6, in <module>
    print(to_rna("Q"))  # <-- Note, "Q" is not in the translation dictionary.
          ~~~~~~^^^^^
  File "<python-input-3>", line 3, in to_rna
    return translation[dna_letter]
           ~~~~~~~~~~~^^^^^^^^^^^^
KeyError: 'Q' # <-- No 'Q' key found in the translation dict.
```

</details>


### `TypeError`

Thông thường, `TypeError` được ném ra khi sai kiểu dữ liệu (*data type*) được truyền vào một hàm hoặc được dùng trong một phép toán.
Ví dụ, truyền một `list` vào một hàm vốn kỳ vọng thao tác trên một chuỗi (`string`).



<details>
<summary>Nhấn vào đây để xem ví dụ mã nguồn.</summary>


Xét đoạn mã sau.

```python
def hello(name):  # <-- This function expects a string.
    return 'Hello, ' + name + '!' # <-- It is using string concatenation.


print(hello(100))  # <-- 100 is a number.  You cannot concatenate a string to a number.
```

Khi chạy đoạn mã đó, kết quả sẽ là một lỗi tương tự như sau (_hãy chú ý dòng cuối cùng_):

```
Traceback (most recent call last):
  File "<python-input-6>", line 5, in <module>
    print(hello(100))  # <-- 100 is a number.  You cannot concatenate a string to a number.
          ~~~~~^^^^^
  File "<python-input-6>", line 2, in hello
    return 'Hello, ' + name + '!' # <-- It is using string concatenation.
           ~~~~~~~~~~^~~~~~
TypeError: can only concatenate str (not "int") to str # <-- Concatenation is not supported between str and int. 
```


</details>


### `ValueError`

`ValueError` thường được ném ra khi một giá trị không hợp lệ được truyền vào một hàm.


<details>
<summary>Nhấn vào đây để xem ví dụ mã nguồn.</summary>


Lưu ý rằng [căn bậc hai][square-root] "thực" chỉ tồn tại với các số dương và số không.
Gọi `math.sqrt(-1)` sẽ ném ra `ValueError` vì `-1` và các số âm khác không phải là giá trị hợp lệ cho căn bậc hai.
Theo thuật ngữ kỹ thuật (_toán học_), `sqrt(-1)` không nằm [trong tập xác định của Số thực][imaginary-numbers].


```python
import math

math.sqrt(-1)
```

Khi chạy đoạn mã đó, kết quả sẽ là một lỗi tương tự như sau (_hãy chú ý dòng cuối cùng_):

```
Traceback (most recent call last):
  File "<python-input-7>", line 3, in <module>
    math.sqrt(-1)
    ~~~~~~~~~^^^^
ValueError: expected a nonnegative input, got -1.0
```


</details>


<a id="using-print"></a>
## Sử dụng `print()`

Đôi khi chương trình không ném ra lỗi, nhưng giá trị nhận được lại không như kỳ vọng.
Điều này đặc biệt khó hiểu nếu giá trị đó là kết quả của một chuỗi các phép tính.
Khi gặp tình huống này, bạn nên kiểm tra giá trị tại từng bước trong chuỗi phép tính để tìm ra bước nào đang hoạt động sai.
Hàm [`print()`][print] có thể được dùng để xuất giá trị ra cửa sổ dòng lệnh (console).
Dưới đây là ví dụ về một hàm không trả về giá trị như mong đợi:

```python
def halve_and_quadruple(num): # <-- The intent is to pass an integer, and get an integer back.
    return (num / 2) * 4
```

Khi truyền `5` vào hàm trên, giá trị kỳ vọng là `8`, nhưng nó lại trả về `10.0`.
Để gỡ lỗi, phép tính được tách nhỏ để có thể kiểm tra giá trị ở từng bước:


```python
def halve_and_quadruple(num):
    print(num)           # <-- Verify the number in is what is expected.  Prints 5.
    print(num / 2)       # <-- We'd like this to be an int, but this prints 2.5! We've found our mistake.
    print((num / 2) * 4) # <-- This makes sense, since 2.5 x 4 = 10.0.
    return (num / 2) * 4
```

Các lời gọi `print()` cho thấy chúng ta đã dùng `/` (_[phép chia luôn trả về float][division-operator]_) trong khi đáng ra phải dùng `//` (_[toán tử chia lấy phần nguyên][floor-division-operator]_).


<a id="logging"></a>
## Logging

Bạn có thể sử dụng [module logging][logging-module] tương tự như `print()`, nhưng nó mạnh mẽ hơn nhiều.
Nội dung được ghi log có thể được cấu hình theo mức độ nghiêm trọng (ví dụ: `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`).
Một lời gọi đến hàm `logging.error` có thể truyền `True` vào tham số (*parameter*) `exc_info`, giúp ghi thêm stack trace vào log cho bạn.
Bằng cách cấu hình nhiều handler, logging có thể ghi dữ liệu ra nhiều nơi khác nhau chỉ với cùng một hàm ghi log.

Các chi tiết cụ thể nằm ngoài phạm vi của tài liệu này, nhưng bạn có thể tìm thấy các bài hướng dẫn hay về module này:

- [Hướng dẫn cơ bản][basic-logging-tutorial]
- [Hướng dẫn nâng cao][advanced-logging-tutorial]
- [Công thức và chiến lược][logging-cookbook]
- [Xây dựng decorator để ghi log][logging-decorator] (bài viết trả phí)

Dưới đây là một ví dụ nhanh về việc ghi log ra cửa sổ dòng lệnh (console):

```python
import logging

logging.basicConfig(level=logging.INFO) # <-- Configures minimum logging level as INFO.

def halve_and_quadruple(num): 
    logging.info(f" num == {num}")
    return (num // 2) * 4
    
print(halve_and_quadruple(5))
```

Mức log được cấu hình là `INFO` vì mức mặc định là `WARNING`.
Chạy đoạn mã này sẽ cho kết quả đầu ra như sau trên console:

```python
INFO:root: num == 5
8
```

Để lưu log lâu dài, logger có thể được cấu hình để ghi ra tệp:

```python
import logging


logging.basicConfig(filename='example.log', level=logging.INFO) # <-- Configures the output file name to example.log and the minimum logging level as INFO.

def halve_and_quadruple(num):
    logging.info(f" num == {num}") # <-- Prints INFO:root: num == 5 to the example.log file.
    return (num // 2) * 4
```

Khi đó, `print(halve_and_quadruple(5))` sẽ ghi `INFO:root: num == 5` vào tệp `example.log`.


## assert

[`assert`][assert] là một câu lệnh luôn phải cho kết quả `True`, trừ khi có bug trong chương trình.
Khi một `assert` cho kết quả `False`, nó sẽ ném ra [`AssertionError`][assertionerror].
Traceback của `AssertionError` có thể bao gồm một thông báo tuỳ chọn nằm trong câu lệnh `assert`.
Mặc dù thông báo này không bắt buộc, nhưng bạn nên luôn thêm nó vào mỗi câu lệnh `assert`.

Dưới đây là một ví dụ về cách dùng `assert`:

```python
>>> def int_division(dividend, divisor):
...     assert divisor != 0, "divisor must not be 0"
...     return dividend // divisor
...
>>> print(int_division(2, 1))
2
>>> print(int_division(2, 0))
Traceback (most recent call last):
  File <stdin>, line 7, in <module>
    print(int_division(2, 0))
          ^^^^^^^^^^^^^^^^^^
  File <stdin>, line 2, in int_division
    assert divisor != 0, "divisor must not be 0"
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: divisor must not be 0
```

Nếu bắt đầu đọc traceback từ dưới lên (_như chúng ta vẫn nên làm_), bạn sẽ nhanh chóng thấy vấn đề là không được truyền `0` làm `divisor`.

`assert` cũng có thể được dùng để kiểm tra xem một giá trị có đúng kiểu dữ liệu mong đợi hay không:

```python
>>> import numbers
...
...
... def int_division(dividend, divisor):
...     assert divisor != 0, "divisor must not be 0"
...     assert isinstance(divisor, numbers.Number), "divisor must be a number"
...     return dividend // divisor
...
>>> print(int_division(2, 1))
2
>>> print(int_division(2, '0'))

Traceback (most recent call last):
  File <stdin>, line 11, in <module>
    print(int_division(2, '0'))
          ^^^^^^^^^^^^^^^^^^^^
  File <stdin>, line 6, in int_division
    assert isinstance(divisor, numbers.Number), "divisor must be a number"
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: divisor must be a number
```

Khi đã xác định được bug, bạn nên thay thế `assert` bằng cơ chế xử lý lỗi phù hợp.
Điều này là do tất cả các câu lệnh `assert` đều có thể bị vô hiệu hoá khi chạy Python với tuỳ chọn `-O` hoặc `-OO`, hoặc khi đặt biến môi trường `PYTHONOPTIMIZE` thành `1` hoặc `2`.
Đặt `PYTHONOPTIMIZE` bằng `1` tương đương với việc chạy Python kèm tuỳ chọn `-O`, giúp vô hiệu hoá các câu lệnh assert.
Đặt `PYTHONOPTIMIZE` bằng `2` tương đương với việc chạy Python kèm tuỳ chọn `-OO`, vừa vô hiệu hoá assert vừa xoá các docstring khỏi bytecode.
Giảm bớt bytecode là một cách giúp mã nguồn chạy nhanh hơn.


<a id="python-debugger"></a>
## Trình gỡ lỗi Python (Python Debugger)

Python có sẵn một trình gỡ lỗi tích hợp là [pdb][pdb].
Bạn có thể dùng nó để chạy từng dòng mã một và kiểm tra giá trị của các biến.
Bạn cũng có thể đặt các breakpoint bằng công cụ này.

Để xem thêm chi tiết và mẹo sử dụng:

- [module pdb][pdb]
- [pdb trên Real Python][pdb-real-python]
- [ipdb: phiên bản nâng cao của pdb][ipdb-betterstack]
- [pdb và pytest][pdb-pytest-capital-one]

[advanced-logging-tutorial]: https://docs.python.org/3/howto/logging.html#logging-advanced-tutorial
[assert-tutorial]: https://dbader.org/blog/python-assert-tutorial
[assert]: https://docs.python.org/3/reference/simple_stmts.html#the-assert-statement
[assertionerror]: https://www.geeksforgeeks.org/python-assertion-error/
[basic-logging-tutorial]: https://docs.python.org/3/howto/logging.html#basic-logging-tutorial
[division-operator]: https://docs.python.org/3/tutorial/introduction.html#numbers
[exception-hierarchy]: https://docs.python.org/3/library/exceptions.html#exception-hierarchy
[floor-division-operator]: https://docs.python.org/3/glossary.html#term-floor-division
[imaginary-numbers]: https://en.wikipedia.org/wiki/Imaginary_unit#Terminology
[ipdb-betterstack]: https://betterstack.com/community/guides/scaling-python/python-debugging/
[logging-cookbook]: https://docs.python.org/3/howto/logging-cookbook.html#logging-cookbook
[logging-decorator]: https://www.pythonpapers.com/p/python-101-creating-a-logging-decorator
[logging-module]: https://docs.python.org/3/library/logging.html#module-logging
[pdb-pytest-capital-one]: https://www.capitalone.com/tech/software-engineering/how-to-use-python-debugger-pdb/
[pdb-real-python]: https://realpython.com/python-debugging-pdb/
[pdb]: https://docs.python.org/3/library/pdb.html#module-pdb
[print]: https://docs.python.org/3/builtins/functions.html#print
[square-root]: https://en.wikipedia.org/wiki/Square_root
[uses-and-abuses-of-assert]: https://nocomplexity.com/stop-using-assert/