# Giới thiệu

Python có ba kiểu số dựng sẵn (*built-in*) khác nhau: số nguyên ([`int`][int]), số thực dấu phẩy động ([`float`][float]) và số phức ([`complex`][complex]).
Phân số ([`fractions.Fraction`][fractions]) và số thập phân ([`decimal.Decimal`][decimals]) cũng có sẵn khi bạn import từ thư viện chuẩn (*standard library*).

Các số nguyên, bao gồm cả số hệ thập lục phân ([_`hex()`_][hex]), hệ bát phân ([_`oct()`_][oct]) và hệ nhị phân ([_`bin()`_][bin]) **không có** phần thập phân, cũng được xác định là `ints`:

```python
# Ints are whole numbers.
>>> 1234
1234
>>> type(1234)
<class 'int'>

>>> -12
-12
```

Các số có chứa dấu chấm thập phân (dù có phần lẻ hay không) được xác định là `floats`:

```python
>>> 3.45
3.45
>>> type(3.45)
<class 'float'>
```

## Số học

Python hỗ trợ đầy đủ các phép toán số học giữa những kiểu số khác nhau này, và sẽ tự chuyển đổi các số có phạm vi hẹp hơn sang kiểu có phạm vi rộng hơn tương ứng khi dùng với các toán tử số học hai ngôi (`+`, `-`, `*`, `/`, `//`, và `%`).

Tất cả các kiểu số (ngoại trừ số phức) đều hỗ trợ mọi [phép toán số học][arithmetic-operations], được tính toán theo [thứ tự ưu tiên toán tử][operator precedence].
Hỗ trợ cho các hàm toán học (ngoài `+` và `-`) đối với số phức có thể được tìm thấy trong module [cmath][cmath].

### Phép cộng và phép trừ

Toán tử cộng và trừ hoạt động giống như trong toán học thông thường.
Nếu một hoặc nhiều toán hạng là `float`, các toán hạng `int` còn lại cũng sẽ được chuyển đổi thành `float`:

```python
>>> 5 - 3
2
# The int is widened to a float here, and a float is returned.
>>> 3 + 4.0
7.0
```

### Phép nhân

Tương tự như phép cộng và phép trừ, phép nhân sẽ chuyển đổi các số có phạm vi hẹp hơn để khớp với kiểu có phạm vi rộng hơn tương ứng:

```python
>>> 3 * 2
6

>>> 3 * 2.0
6.0
```

### Phép chia

Phép chia luôn trả về một `float`, ngay cả khi kết quả là một số nguyên:

```python
>>> 6/5
1.2

>>> 6/2
3.0
```

### Phép chia lấy phần nguyên

Nếu cần kết quả là `int`, bạn có thể dùng phép chia lấy phần nguyên (*floor division*) để cắt bỏ phần thập phân.
Phép chia lấy phần nguyên được thực hiện bằng toán tử `//`:

```python
>>> 6//5
1

>>> 6//2
3
```

### Phép chia lấy dư

Toán tử modulo (`%`) trả về phần dư của phép chia giữa hai toán hạng:

```python
# The result of % is zero here, because dividing 8 by 2 leaves no remainder
>>> 8 % 2
0

# The result of % is 2 here, because 3 only goes into 5 once, with 2 left over
>>> 5 % 3
2
```

Một cách khác để hình dung 5 % 3:

```python
>>> whole_part = int(5/3)
1

>>> decimal_part = 5/3 - whole_part
0.6666666666666667

>>> whole_remainder = decimal_part * 3
2.0
```

## Luỹ thừa

Phép luỹ thừa được thực hiện bằng toán tử `**`:

```python
>>> 2 ** 3
8

>>> 4 ** 0.5
2
```

## Chuyển đổi kiểu

Bạn có thể chuyển đổi số từ `int` sang `floats` và từ `floats` sang `int` bằng các hàm dựng sẵn `int()` và `float()`:

```python
>>> int(3.45)
3

>>> float(3)
3.0
```

## Làm tròn

Python cung cấp hàm dựng sẵn [`round(<number>, <decimal_places>)`][round] để làm tròn một số dấu phẩy động đến số chữ số thập phân cho trước.
Nếu không chỉ định số chữ số thập phân, số sẽ được làm tròn đến số nguyên gần nhất và trả về một `int`:

```python
>>> round(3.1415926535, 2)
3.14

>>> round(3.1415926535)
3
```

## Thứ tự ưu tiên và dấu ngoặc đơn

Python cho phép bạn dùng dấu ngoặc đơn để nhóm các biểu thức (*expression*).
Cách này hữu ích khi bạn muốn ghi đè thứ tự thực hiện phép toán mặc định.

```python
>>> 2 + 3 * 4
14

>>> (2 + 3) * 4
20
```

Python tuân theo quy tắc [PEMDAS][pemdas] cho thứ tự ưu tiên toán tử.
Điều này có nghĩa là các phép tính trong `()` có độ ưu tiên cao nhất, tiếp theo là `**`, rồi đến `*`, `/`, `//`, `%`, `+`, và `-`:

```python
>>> 2 + 3 - 4 * 4
-11

>>> (2 + 3 - 4) * 4
4

# In the following example, the `**` operator has the highest priority, then `*`, then `+`
# Meaning we first do 4 ** 4, then 3 * 256, then 2 + 768
>>> 2 + 3 * 4 ** 4
770
```

## Độ chính xác và biểu diễn

Số nguyên trong Python có [độ chính xác tuỳ ý][arbitrary-precision] — số lượng chữ số chỉ bị giới hạn bởi bộ nhớ khả dụng của hệ thống máy chủ.

Số thực dấu phẩy động thường được cài đặt bằng kiểu `double` trong C (_độ chính xác 15 chữ số thập phân_), nhưng cách biểu diễn sẽ thay đổi tuỳ theo hệ thống máy chủ.
Số phức có phần thực (`real`) và phần ảo (`imaginary`), cả hai đều được biểu diễn bằng số thực dấu phẩy động.

Để thảo luận chi tiết hơn về các vấn đề và giới hạn của số học dấu phẩy động trên các ngôn ngữ lập trình, bạn có thể xem [0.30000000000000004.com][0.30000000000000004.com] và [Hướng dẫn Python][floating point math].

[0.30000000000000004.com]: https://0.30000000000000004.com/
[arbitrary-precision]: https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic
[arithmetic-operations]: https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex
[bin]: https://docs.python.org/3/library/functions.html#bin
[cmath]: https://docs.python.org/3.9/library/cmath.html
[complex]: https://docs.python.org/3/library/functions.html#complex
[decimals]: https://docs.python.org/3/library/decimal.html#module-decimal
[float]: https://docs.python.org/3/library/functions.html#float
[floating point math]: https://docs.python.org/3.9/tutorial/floatingpoint.html
[fractions]: https://docs.python.org/3/library/fractions.html
[hex]: https://docs.python.org/3/library/functions.html#hex
[int]: https://docs.python.org/3/library/functions.html#int
[oct]: https://docs.python.org/3/library/functions.html#oct
[operator precedence]: https://docs.python.org/3/reference/expressions.html#operator-precedence
[pemdas]: https://mathworld.wolfram.com/PEMDAS.html
[round]: https://docs.python.org/3/library/functions.html#round
