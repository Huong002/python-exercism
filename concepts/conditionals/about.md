# Giới thiệu

Trong Python, các câu lệnh (*statement*) [`if`][if statement], `elif` (_viết tắt của 'else and if'_) và `else` được dùng để [điều khiển luồng][control flow tools] thực thi và đưa ra quyết định trong chương trình.
Khác với nhiều ngôn ngữ lập trình khác, Python phiên bản 3.9 trở về trước không có câu lệnh case-switch chính thức, mà thay vào đó dùng nhiều câu lệnh `elif` để phục vụ mục đích tương tự.

Python 3.10 giới thiệu một biến thể của câu lệnh case-switch gọi là `pattern matching`, nội dung này sẽ được trình bày riêng trong một concept khác.

Các câu lệnh điều kiện sử dụng các biểu thức (*expression*) phải cho ra kết quả `True` hoặc `False` -- bằng cách trả về trực tiếp một `bool`, hoặc bằng cách đánh giá giá trị ["truthy" hoặc "falsy"][truth value testing].


```python
x = 10
y = 5

# The comparison '>' returns the bool 'True',
# so the statement is printed.
if x > y:
    print("x is greater than y")
...
>>> x is greater than y
```

Khi đi kèm với `if`, một khối mã `else` tuỳ chọn sẽ được thực thi khi điều kiện `if` ban đầu đánh giá ra `False`:

```python
x = 5
y = 10

# The comparison '>' here returns the bool False,
# so the 'else' block is executed instead of the 'if' block.
if x > y:
    print("x is greater than y")
else:
    print("y is greater than x")
...
>>> y is greater than x
```

`elif` cho phép kiểm tra nhiều điều kiện/nhánh khác nhau.

```python
x = 5
y = 10
z = 20

# The elif statement allows for the checking of more conditions.
if x > y > z:
    print("x is greater than y and z")
elif y > x > z:
    print("y is greater than x and z")
else:
    print("z is greater than x and y")
...
>>> z is greater than x and y
```

[Phép toán boolean][boolean operations] và [phép so sánh][comparisons] có thể được kết hợp với câu lệnh điều kiện để kiểm tra các trường hợp phức tạp hơn:


```python
>>> def classic_fizzbuzz(number):
...     if number % 3 == 0 and number % 5 == 0:
...         say = 'FizzBuzz!'
...     elif number % 5 == 0:
...         say = 'Buzz!'
...     elif number % 3 == 0:
...         say = 'Fizz!'
...     else:
...         say = str(number)
...
...     return say
        
>>> classic_fizzbuzz(15)
'FizzBuzz!'

>>> classic_fizzbuzz(13)
'13'
```

Ngoài ra, ví dụ trên có thể được viết lại để chỉ sử dụng các câu lệnh `if` kèm với `returns`.
Tuy nhiên, việc viết lại theo cách này có thể làm mờ đi ý định rằng các điều kiện đó là [_loại trừ lẫn nhau_][mutually-exclusive] và có thể dẫn đến bug hoặc khó khăn khi bảo trì về sau.


```python
>>> def classic_fizzbuzz(number):
...     if number % 3 == 0 and number % 5 == 0:
...         return 'FizzBuzz!'
...     if number % 5 == 0:
...         return 'Buzz!'
...     if number % 3 == 0:
...         return 'Fizz!'
...
...     return str(number)

>>> classic_fizzbuzz(15)
'FizzBuzz!'

>>> classic_fizzbuzz(13)
'13'
```


Các câu lệnh điều kiện cũng có thể được lồng vào nhau.


```python
>>> def driving_status(driver_age, test_score):
...     if test_score >= 80:
...         if 18 > driver_age >= 16:
...             status = "Student driver, needs supervision."
...         elif driver_age == 18:
...             status = "Permitted driver, on probation."
...         elif driver_age > 18:
...             status = "Fully licensed driver."
...     else:
...         status = "Unlicensed!"
...
...     return status


>>> driving_status(63, 78)
'Unlicensed!'

>>> driving_status(16, 81)
'Student driver, needs supervision.'

>>> driving_status(23, 80)
'Fully licensed driver.'
```

## Biểu thức điều kiện hay "toán tử ba ngôi"

Mặc dù Python không có toán tử ba ngôi `?` riêng biệt, bạn vẫn có thể viết các `conditional expressions` trên một dòng.
Chúng có dạng `<value if True> if <conditional test> else <value if False>`.
Vì các biểu thức này có thể trở nên khó đọc, chúng ta chỉ nên dùng dạng một dòng này khi nó giúp rút gọn code và tăng khả năng đọc hiểu.


```python
>>> def just_the_buzz(number):
...     return 'Buzz!' if number % 5 == 0 else str(number)
    
>>> just_the_buzz(15)
'Buzz!'

>>> just_the_buzz(7)
'7'
```

## Truthy và Falsy

Trong Python, bất kỳ đối tượng nào cũng có thể được kiểm tra [giá trị chân lý][truth value testing], và do đó có thể dùng với câu lệnh điều kiện, phép so sánh hoặc phép toán boolean.
Các đối tượng được đánh giá theo cách này được coi là "truthy" hoặc "falsy", và được sử dụng trong một `boolean context`.

```python
>>> def truthy_test(thing):
...     if thing:
...         print('This is Truthy.')
...     else:
...         print("Nope. It's Falsy.")


# Empty container objects are considered Falsy.
>>> truthy_test([])
"Nope. It's Falsy."

>>> truthy_test(['bear', 'pig', 'giraffe'])
'This is Truthy.'

# Empty strings are considered Falsy.
>>> truthy_test('')
"Nope. It's Falsy."

>>> truthy_test('yes')
'This is Truthy.'

# 0 is also considered Falsy.
>>> truthy_test(0)
"Nope. It's Falsy."
```

[boolean operations]: https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not
[comparisons]: https://docs.python.org/3/library/stdtypes.html#comparisons
[control flow tools]: https://docs.python.org/3/tutorial/controlflow.html#more-control-flow-tools
[if statement]: https://docs.python.org/3/reference/compound_stmts.html#the-if-statement
[mutually-exclusive]: https://stackoverflow.com/a/22783232
[truth value testing]: https://docs.python.org/3/library/stdtypes.html#truth-value-testing
