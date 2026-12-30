# Giới thiệu

Python có hai cấu trúc vòng lặp.
Vòng lặp `while` dùng cho vòng lặp _không xác định_ (không biết trước số lần), còn vòng lặp `for` dùng cho vòng lặp _xác định_ (có đếm số lần).
Các từ khóa `break`, `continue` và `else` giúp tùy chỉnh hành vi của vòng lặp.
`range()` và `enumerate()` hỗ trợ đếm vòng lặp và indexing.


## While

Vòng lặp [`while`][while statement] sẽ tiếp tục thực thi chừng nào `loop expression` hay biểu thức điều kiện còn đánh giá thành `True` trong một [ngữ cảnh boolean (`boolean context`)][truth value testing], và kết thúc khi biểu thức đó đánh giá thành `False`:

```python

# Lists are considered "truthy" in a boolean context if they
# contain one or more values, and "falsy" if they are empty.

>>> placeholders = ["spam", "ham", "eggs", "green_spam", "green_ham", "green_eggs"]

>>> while placeholders:
...     print(placeholders.pop(0))
...
'spam'
'ham'
'eggs'
'green_spam'
'green_ham'
'green_eggs'
```


## For

Vòng lặp (`loop`) [`for`][for statement] cơ bản trong Python dễ hiểu hơn nếu coi như _`for each`_, tức là lần lượt đi qua các giá trị của bất kỳ [đối tượng khả lặp (*iterable*)][iterable] nào và dừng lại khi lời gọi [`next()`][next built-in] không còn trả về giá trị nữa:

```python

>>> word_list = ["bird", "chicken", "barrel", "bongo"]

>>> for word in word_list:
...    if word.startswith("b"):
...        print(f"{word.title()} starts with a B.")
...    else:
...        print(f"{word.title()} doesn't start with a B.")
...
'Bird starts with a B.'
'Chicken doesn\'t start with a B.'
'Barrel starts with a B.'
'Bongo starts with a B.'
```


## Đối tượng dãy số range()

Khi không có một đối tượng `iterable` cụ thể nào được cung cấp, dãy số đặc biệt [`range()`][range] sẽ được dùng làm bộ đếm cho vòng lặp.
`range()` yêu cầu một giá trị `int` làm điểm `stop` (dừng trước giá trị đó), và có thể nhận thêm các tham số (*parameter*) tùy chọn là `start` và `step`.
Nếu không truyền số `start`, dãy số sẽ bắt đầu từ 0.
Các đối tượng `range()` có tính **lazy** (_giá trị chỉ được tạo khi được yêu cầu_), hỗ trợ mọi [phép toán dãy phổ biến][common sequence operations] và chỉ chiếm một lượng bộ nhớ cố định bất kể độ dài dãy được chỉ định.

```python
# Here we use range to produce some numbers, rather than creating a list of them in memory.
# The values will start with 1 and stop *before* 7

>>> for number in range(1, 7):
...    if number % 2 == 0:
...       print(f"{number} is even.")
...    else:
...       print(f"{number} is odd.")
'1 is odd.'
'2 is even.'
'3 is odd.'
'4 is even.'
'5 is odd.'
'6 is even.'

# range() can also take a *step* parameter.
# Here we use range to produce only the "odd" numbers, starting with 3 and stopping *before* 15.

>>> for number in range(3, 15, 2):
...    if number % 2 == 0:
...       print(f"{number} is even.")
...    else:
...       print(f"{number} is odd.")
...
'3 is odd.'
'5 is odd.'
'7 is odd.'
'9 is odd.'
'11 is odd.'
'13 is odd.'
```


## Giá trị và chỉ số với enumerate()

Nếu cần cả giá trị lẫn chỉ số (index) của chúng, hàm dựng sẵn [`enumerate(<iterable>)`][enumerate] sẽ trả về các cặp (`index`, `value`):

```python

>>> word_list = ["bird", "chicken", "barrel", "apple"]

# *index* and *word* are the loop variables.
# Loop variables can be any valid python name.

>>> for index, word in enumerate(word_list):
...    if word.startswith("b"):
...        print(f"{word.title()} (at index {index}) starts with a B.")
...    else:
...        print(f"{word.title()} (at index {index}) doesn't start with a B.")
...
'Bird (at index 0) starts with a B.'
'Chicken (at index 1) doesn\'t start with a B.'
'Barrel (at index 2) starts with a B.'
'Apple (at index 3) doesn\'t start with a B.'


# The same method can be used as a "lookup" for pairing items between two lists.
# Of course, if the lengths or indexes don't line up, this doesn't work.

>>> word_list = ["cat", "chicken", "barrel", "apple", "spinach"]
>>> category_list = ["mammal", "bird", "thing", "fruit", "vegetable"]

>>> for index, word in enumerate(word_list):
...    print(f"{word.title()} is in category: {category_list[index]}.")
...
'Cat is in category: mammal.'
'Chicken is in category: bird.'
'Barrel is in category: thing.'
'Apple is in category: fruit.'
'Spinach is in category: vegetable.'
```


## Thay đổi hành vi vòng lặp

Từ khóa [`continue`][continue statement] có thể được dùng để bỏ qua phần còn lại và chuyển sang lượt lặp tiếp theo:

```python
word_list = ["bird", "chicken", "barrel", "bongo", "sliver", "apple", "bear"]

# This will skip *bird*, at index 0
for index, word in enumerate(word_list):
    if index == 0:
        continue
    if word.startswith("b"):
        print(f"{word.title()} (at index {index}) starts with a b.")

'Barrel (at index 2) starts with a b.'
'Bongo (at index 3) starts with a b.'
'Bear (at index 6) starts with a b.'
```


Từ khóa [`break`][break statement] (_giống nhiều ngôn ngữ họ C_) có thể được dùng để dừng hẳn quá trình lặp và "thoát khỏi" vòng lặp (`loop`) bao ngoài gần nhất:

```python
>>>  word_list = ["bird", "chicken", "barrel", "bongo", "sliver", "apple"]

>>> for index, word in enumerate(word_list):
...    if word.startswith("b"):
...        print(f"{word.title()} (at index {index}) starts with a B.")
...    elif word == "sliver":
...       break
...    else:
...       print(f"{word.title()} doesn't start with a B.")
... print("loop broken.")
...
'Bird (at index 0) starts with a B.'
'Chicken doesn\'t start with a B.'
'Barrel (at index 2) starts with a B.'
'Bongo (at index 3) starts with a B.'
'loop broken.'
```

[break statement]: https://docs.python.org/3/reference/simple_stmts.html#the-break-statement
[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[continue statement]: https://docs.python.org/3/reference/simple_stmts.html#the-continue-statement
[enumerate]: https://docs.python.org/3/library/functions.html#enumerate
[for statement]: https://docs.python.org/3/reference/compound_stmts.html#for
[iterable]: https://docs.python.org/3/glossary.html#term-iterable
[next built-in]: https://docs.python.org/3/library/functions.html#next
[range]: https://docs.python.org/3/library/stdtypes.html#range
[truth value testing]: https://docs.python.org/3/library/stdtypes.html#truth-value-testing
[while statement]: https://docs.python.org/3/reference/compound_stmts.html#the-while-statement
