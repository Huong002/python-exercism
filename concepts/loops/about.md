<a id="loops"></a>
# Vòng lặp

Python có hai cấu trúc vòng lặp.
Vòng lặp `while` dùng cho việc lặp _không xác định_ (không đếm trước số lần), còn vòng lặp `for` dùng cho việc lặp _xác định_ (có đếm số lần).
Các từ khoá `break`, `continue` và `else` giúp tuỳ chỉnh hành vi của vòng lặp.
`range()` và `enumerate()` hỗ trợ đếm số lần lặp và đánh chỉ mục.

<a id="while"></a>
## While

Vòng lặp [`while`][while statement] sẽ tiếp tục thực thi chừng nào `loop expression` hay biểu thức (*expression*) "kiểm tra" còn cho giá trị `True` trong một [`boolean context`][truth value testing], và kết thúc khi nó cho giá trị `False`:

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

<a id="for"></a>
## For

Vòng lặp [`for`][for statement] `loop` cơ bản trong Python được mô tả chính xác hơn là một _`for each`_, nó duyệt lần lượt qua các giá trị của bất kỳ [đối tượng khả lặp][iterable] (*iterable*) nào, và kết thúc khi không còn giá trị nào được trả về từ lời gọi [`next()`][next built-in] (_ném ra [`StopIteration`][stopiteration]_).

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


<a id="sequence-object-range"></a>
## Đối tượng dãy `range()`

Khi không có một `iterable` cụ thể nào được cung cấp, dãy đặc biệt [`range()`][range] được dùng làm bộ đếm vòng lặp.
`range()` yêu cầu một `int` để làm mốc `stop` (dừng trước giá trị này), và có thể nhận thêm các tham số (*parameter*) tuỳ chọn là `start` và `step`.
Nếu không cung cấp số `start`, dãy sẽ bắt đầu từ 0.
Đối tượng `range()` hoạt động theo cơ chế **lười** (_giá trị chỉ được sinh ra khi được yêu cầu_), hỗ trợ mọi [thao tác dãy phổ biến][common sequence operations] và chiếm một lượng bộ nhớ cố định, bất kể dãy được chỉ định dài đến đâu.
Điều thú vị là `range()` [_không phải là một iterator_][range is not an iterator], và có thể được dùng trong nhiều ngữ cảnh không phải vòng lặp khi cần một dãy số.


```python
# Here we use range to produce some numbers, rather than creating a list of them in memory.
# The values will start with 1 and stop *before* 7.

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


<a id="values-and-indexes-with-enumerate"></a>
## Giá trị và chỉ mục với `enumerate()`

Nếu bạn cần cả giá trị lẫn chỉ mục, hàm dựng sẵn [`enumerate(<iterable>)`][enumerate] sẽ trả về một [`iterator`][iterator] duyệt qua các cặp (`index`, `value`):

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

Hàm `enumerate(<iterable>)` cũng có thể được đặt để `start` việc đếm chỉ mục từ một số khác:


```python
# Here, the index count will start at 1.
>>> for position, word in enumerate(word_list, start=1):
...    if word.startswith("b"):
...        print(f"{word.title()} (at position {position}) starts with a B.")
...    else:
...        print(f"{word.title()} (at position {position}) doesn't start with a B.")
...
'Bird (at position 1) starts with a B.'
'Chicken (at position 2) doesn\'t start with a B.'
'Barrel (at position 3) starts with a B.'
'Apple (at position 4) doesn\'t start with a B.'
```


<a id="altering-loop-behavior"></a>
## Thay đổi hành vi vòng lặp

Từ khoá [`continue`][continue statement] có thể được dùng để bỏ qua phần còn lại và chuyển sang chu kỳ lặp tiếp theo:

```python
>>> word_list = ["bird", "chicken", "barrel", "bongo", "sliver", "apple", "bear"]
...
... # This will skip *bird*, at index 0
... for index, word in enumerate(word_list):
...     if index == 0:
...         continue
...     if word.startswith("b"):
...         print(f"{word.title()} (at index {index}) starts with a b.")
...
'Barrel (at index 2) starts with a b.'
'Bongo (at index 3) starts with a b.'
'Bear (at index 6) starts with a b.'
```


Từ khoá [`break`][break statement] (_tương tự trong nhiều ngôn ngữ họ C_) có thể được dùng để dừng việc lặp và "thoát ra khỏi" `loop` bao ngoài gần nhất:

```python
>>>  word_list = ["bird", "chicken", "barrel", "bongo", "sliver", "apple"]

>>> for index, word in enumerate(word_list):
...    if word.startswith("b"):
...        print(f"{word.title()} (at index {index}) starts with a B.")
...    elif word == "sliver":
...        break
...    else:
...        print(f"{word.title()} doesn't start with a B.")
... print("loop broken.")
...
'Bird (at index 0) starts with a B.'
'Chicken doesn\'t start with a B.'
'Barrel (at index 2) starts with a B.'
'Bongo (at index 3) starts with a B.'
'loop broken.'
```


Mệnh đề [`else` của vòng lặp][loop else] là nét đặc trưng của Python và có thể được dùng cho các hành động "tổng kết" hay "kết thúc" khi việc lặp đã đi hết các phần tử.
Các câu lệnh (*statement*) nằm sau từ khoá `else` sẽ không thực thi nếu vòng lặp kết thúc thông qua `break`:


```python
>>> word_list = ["bird", "chicken", "barrel", "bongo", "sliver", "apple"]

# Using enumerate to get both an index and a value.

>>> for index, word in enumerate(word_list):
...    word = word.title()
...    if word.startswith("B"):
...        print(f"{word} (at index {index}) starts with a B.")
...
... # This executes once *StopIteration* is raised and 
... # There are no more items to iterate through.
... # Note the indentation, which lines up with the for keyword.
... else:
...    print(f"Found the above b-words, out of {len(word_list)} words in the word list.")
...
'Bird (at index 0) starts with a B.'
'Barrel (at index 2) starts with a B.'
'Bongo (at index 3) starts with a B.'
'Found the above b-words, out of 6 words in the word list.'


# Terminating a loop via *break* will bypass the loop *else* clause

>>> for index, word in enumerate(word_list):
...    word = word.title()
...    if word.startswith("B"):
...       print(f"{word} (at index {index}) starts with a B.")
...    if word.startswith("S"):
...        print("Found an S, stopping iteration.")
...        break

... # This statement does not run, because a *break* was triggered.
... else:
...    print(f"Found the above b-words, out of {len(word_list)} words in the word list.")
...
'Bird (at index 0) starts with a B.'
'Barrel (at index 2) starts with a B.'
'Bongo (at index 3) starts with a B.'
'Found an S, stopping iteration.'
```

[break statement]: https://docs.python.org/3/reference/simple_stmts.html#the-break-statement
[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[continue statement]: https://docs.python.org/3/reference/simple_stmts.html#the-continue-statement
[enumerate]: https://docs.python.org/3/library/functions.html#enumerate
[for statement]: https://docs.python.org/3/reference/compound_stmts.html#for
[iterable]: https://docs.python.org/3/glossary.html#term-iterable
[iterator]: https://docs.python.org/3/glossary.html#term-iterator
[loop else]: https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements-and-else-clauses-on-loops
[next built-in]: https://docs.python.org/3/library/functions.html#next
[range is not an iterator]: https://treyhunner.com/2018/02/python-range-is-not-an-iterator/
[range]: https://docs.python.org/3/library/stdtypes.html#range
[stopiteration]: https://docs.python.org/3/library/exceptions.html#StopIteration
[truth value testing]: https://docs.python.org/3/library/stdtypes.html#truth-value-testing
[while statement]: https://docs.python.org/3/reference/compound_stmts.html#the-while-statement
