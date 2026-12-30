# Giới thiệu

Trong Python, các câu lệnh (*statement*) [`if`][if statement], `elif` (_viết tắt của 'else and if'_) và `else` được dùng để [điều khiển luồng][control flow tools] thực thi và đưa ra quyết định trong chương trình.
Khác với nhiều ngôn ngữ lập trình khác, các phiên bản Python 3.9 trở xuống không có câu lệnh case-switch chính thức mà sử dụng nhiều câu lệnh `elif` cho mục đích tương tự.

Python 3.10 giới thiệu một biến thể của câu lệnh case-switch gọi là `pattern matching`, sẽ được trình bày riêng trong một concept khác.

Các câu lệnh điều kiện sử dụng biểu thức (*expression*) phải cho kết quả là `True` hoặc `False` -- bằng cách trả về trực tiếp một `bool`, hoặc thông qua đánh giá ["truthy" hay "falsy"][truth value testing].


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

Khi đi kèm với `if`, khối code tuỳ chọn `else` sẽ thực thi khi điều kiện `if` ban đầu được đánh giá là `False`:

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

Các [phép toán boolean][boolean operations] và [phép so sánh][comparisons] có thể được kết hợp với câu lệnh điều kiện để kiểm tra phức tạp hơn:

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
...     return say

>>> classic_fizzbuzz(15)
'FizzBuzz!'

>>> classic_fizzbuzz(13)
'13'
```


[boolean operations]: https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not
[comparisons]: https://docs.python.org/3/library/stdtypes.html#comparisons
[control flow tools]: https://docs.python.org/3/tutorial/controlflow.html#more-control-flow-tools
[if statement]: https://docs.python.org/3/reference/compound_stmts.html#the-if-statement
[truth value testing]: https://docs.python.org/3/library/stdtypes.html#truth-value-testing
