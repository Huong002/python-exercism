# Nhị phân, bát phân và thập lục phân

Nhị phân, bát phân và thập lục phân (_còn gọi là hex_) là các [hệ đếm][numeral-systems] khác nhau với các cơ số khác nhau.
Hệ nhị phân là cơ số 2, hệ bát phân là cơ số 8 và hệ thập lục phân là cơ số 16.
Trong Python, số nguyên thông thường là cơ số 10.
Nhị phân, bát phân và thập lục phân đều là các cách biểu diễn số nguyên.
Điều này có nghĩa là chúng biểu diễn các số nguyên dương và nguyên âm (_bao gồm cả số không_) không có phần phân số hay thập phân, đồng thời hỗ trợ mọi phép toán mà chúng ta có thể thực hiện với số nguyên.

## Nhị phân

[Nhị phân][binary] là hệ đếm cơ số 2, chỉ sử dụng hai chữ số 0 và 1.
Hệ này thường biểu diễn trạng thái 0 ("tắt") và 1 ("bật") của dòng điện đi qua transistor và công tắc trong máy tính, cũng như điện tích dương và âm trong phương tiện lưu trữ từ tính.
Hệ nhị phân có thể biểu diễn mọi số nguyên được dùng trong cơ số 10.

Dưới đây là một phần nhỏ của hệ cơ số 2, tuy nhiên nó tiếp tục vô hạn và không dừng lại ở 128:

| 128      | 64       | 32       | 16       | 8        | 4        | 2        | 1        |
| -------- | -------- | -------- | -------- | -------- | -------- | -------- | -------- |
| 2 \*\* 7 | 2 \*\* 6 | 2 \*\* 5 | 2 \*\* 4 | 2 \*\* 3 | 2 \*\* 2 | 2 \*\* 1 | 2 \*\* 0 |

Vì vậy, nếu chúng ta muốn biểu diễn số 6 ở dạng nhị phân, kết quả sẽ là 110.

| Giá trị hàng | 4   | 2   | 1   |
| ------------ | --- | --- | --- |
| Số nhị phân  | 1   | 1   | 0   |

Và phép tính sẽ là: `4 + 2 + 0 = 6`

Một ví dụ khác: 19

| Giá trị hàng | 16  | 8   | 4   | 2   | 1   |
| ------------ | --- | --- | --- | --- | --- |
| Số nhị phân  | 1   | 0   | 0   | 1   | 1   |

Số nhị phân sẽ là: 10011
Và phép tính sẽ là: `16 + 0 + 0 + 2 + 1 = 19`

## Hệ nhị phân trong Python

Trong Python, chúng ta có thể biểu diễn giá trị nhị phân bằng tiền tố `0b`.
Nếu ta viết `0b10011`, Python sẽ hiểu đó là một số nhị phân và chuyển nó sang cơ số 10.

```python
>>> 0b10011
19

>>> type(0b10011)
<class 'int'>
```

Số nhị phân trong Python chỉ là một cách viết khác của số nguyên, vì vậy biểu diễn nhị phân **là một số nguyên** trong mọi phép toán số học.

Nếu bạn viết một số có tiền tố `0b` nhưng không hợp lệ trong hệ nhị phân, Python sẽ phát sinh ngoại lệ (*exception*) `SyntaxError`.

```python
Traceback (most recent call last):
  File "c:\binary.py", line 1, in <module>
    0b10211
SyntaxError: invalid digit '2' in binary literal
```

### Phép toán với số nhị phân

Vì số nhị phân là số nguyên, chúng ta có thể thực hiện mọi phép toán trên chúng giống như với số nguyên.

```python
# addition
>>> 0b10011 + 0b10011
38

# multiplication
>>> 0b10011 * 0b10011
361
```

Chúng ta cũng có thể thực hiện các phép toán giữa cả biểu diễn nhị phân và số nguyên thông thường.
Tuy nhiên, các quy tắc toán tử thông thường vẫn được áp dụng: chia hai số nhị phân hoặc hai số nguyên sẽ trả về một `float`, ngay cả khi phép chia không có phần thập phân.

```python
>>> 0b10011 + 19
38

>>> 0b10011/0b10011
1.0

>>> 0b10011/3
6.333333333333333
```


### Chuyển đổi qua lại với biểu diễn nhị phân

Python sẽ tự động chuyển đổi một giá trị nhị phân sang kiểu `int`.
Để chuyển một `int` sang biểu diễn nhị phân, hãy dùng hàm tích hợp [`bin()`][bin].
Hàm `bin()` sẽ trả về một `str` biểu diễn nhị phân tương ứng kèm tiền tố `0b`.

```python
>>> bin(19)
'0b10011'
```

Để chuyển một giá trị nhị phân về số nguyên, chúng ta có thể dùng hàm tích hợp `int()`, truyền vào chuỗi biểu diễn nhị phân và đối số (*argument*) cơ số:

```python
>>> int("0b10011", 2)
19
```

Truyền sai cơ số (_hoặc biểu diễn nhị phân không hợp lệ_) sẽ phát sinh ngoại lệ `ValueError`:

```python
Traceback (most recent call last):
  File "c:\binary.py", line 4, in <module>
    int("0b10011", 3)
ValueError: invalid literal for int() with base 3: '0b10011'
```

### Các method cho số nhị phân

Cũng có một số [method][numeral-systems] đặc biệt mà chúng ta có thể dùng trên số nhị phân.


[`<int>.bit_length()`][bit_length] sẽ trả về số bit cần thiết để biểu diễn số đó:

```python
>>> 0b11011.bit_length()
5
```


[`<int>.bit_count()`][bit_count] sẽ trả về số lượng **bit 1** trong số nhị phân.
Ví dụ, gọi `bit_count()` trên '0b11011' sẽ trả về 4:

```python
>>> 0b11011.bit_count()
4
```


~~~~exercism/note
Nếu bạn làm việc trên máy cá nhân, `bit_count()` yêu cầu tối thiểu Python 3.10.
Trình soạn thảo trực tuyến của Exercism hiện hỗ trợ mọi tính năng đến Python 3.11.
~~~~ 


## Bát phân

[Bát phân][octal] là hệ đếm cơ số 8.
Hệ này sử dụng các chữ số 0, 1, 2, 3, 4, 5, 6 và 7.

Trong Python, chúng ta có thể biểu diễn số bát phân bằng tiền tố `0o`.
Tương tự hệ nhị phân, Python tự động chuyển đổi biểu diễn bát phân thành `int`.

```python
>>> 0o123
83
```

Giống như nhị phân, số bát phân **là int** và hỗ trợ mọi phép toán số nguyên.
Thêm tiền tố `0o` cho một số không thuộc hệ bát phân sẽ phát sinh ngoại lệ `SyntaxError`.

### Chuyển đổi qua lại với biểu diễn bát phân

Để chuyển một `int` sang biểu diễn bát phân, bạn có thể dùng hàm tích hợp [`oct()`][oct].
Hàm này hoạt động tương tự `bin()`, trả về một chuỗi:

```python
>>> oct(83)
'0o123'
```


Để chuyển một số bát phân sang số nguyên, chúng ta có thể dùng hàm `int()`, truyền chuỗi biểu diễn bát phân và cơ số (8) làm đối số:

```python
>>> int("0o123", 8)
83
```

Tương tự nhị phân, truyền sai cơ số sẽ phát sinh ngoại lệ `ValueError`.

## Thập lục phân

[Thập lục phân][hexadecimal] là hệ đếm cơ số 16.
Hệ này sử dụng các chữ số từ 0 đến 9 cùng các chữ cái A, B, C, D, E và F.
A là 10, B là 11, C là 12, D là 13, E là 14 và F là 15.

Chúng ta có thể biểu diễn số thập lục phân trong Python bằng tiền tố `0x`.
Tương tự nhị phân và bát phân, Python sẽ tự động chuyển đổi giá trị thập lục phân thành kiểu `int`.

```python
>>> 0x123
291
```

Cũng như nhị phân và bát phân — giá trị thập lục phân **là int**, và bạn có thể thực hiện mọi phép toán số nguyên với chúng.
Thêm tiền tố `0x` cho một số không thuộc hệ thập lục phân sẽ phát sinh ngoại lệ `SyntaxError`.


### Chuyển đổi qua lại với biểu diễn thập lục phân

Để chuyển một `int` sang biểu diễn thập lục phân, bạn có thể dùng hàm tích hợp [`hex()`][hex].
Hàm này hoạt động tương tự `bin()`, trả về một chuỗi:

```python
>>> hex(291)
'0x123'
```


Để chuyển một biểu diễn thập lục phân sang số nguyên, chúng ta có thể dùng hàm `int()`, truyền vào chuỗi thập lục phân cùng cơ số (16) làm đối số:

```python
>>> int("0x123", 16)
291
```

Tương tự nhị phân và bát phân, truyền sai cơ số sẽ phát sinh ngoại lệ `ValueError`.


[binary]: https://en.wikipedia.org/wiki/Binary_number
[bit_count]:  https://docs.python.org/3/library/stdtypes.html#int.bit_count
[bit_length]: https://docs.python.org/3/library/stdtypes.html#int.bit_length
[hexadecimal]: https://en.wikipedia.org/wiki/Hexadecimal
[numeral-systems]: https://en.wikipedia.org/wiki/Numeral_system
[octal]: https://en.wikipedia.org/wiki/Octal
