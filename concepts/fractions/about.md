# Giới thiệu

Module [`fractions`][fractions] cho phép chúng ta tạo và làm việc với số hữu tỉ ([`rational numbers`][rational]): các phân số có tử số nguyên chia cho mẫu số nguyên.

Ví dụ, chúng ta có thể lưu trữ `2/3` dưới dạng một phân số chính xác thay vì giá trị `float` xấp xỉ là `0.6666...`

## Tạo phân số


Không giống như các số `int`, `float`, và `complex`, phân số không có dạng viết trực tiếp (*literal form*).
Tuy nhiên, hàm tạo phân số khá linh hoạt.

Dễ thấy nhất, nó có thể nhận hai số nguyên.
Các ước số chung được tự động rút gọn, đưa phân số về "dạng tối giản" (_các số nguyên nhỏ nhất biểu diễn chính xác phân số đó_):


```python
>>> from fractions import Fraction

>>> f1 = Fraction(2, 3) # 2/3
>>> f1
Fraction(2, 3)

>>> f2 = Fraction(6, 9)
>>> f2
Fraction(2, 3)  # automatically simplified

>>> f1 == f2
True
```

Hàm tạo phân số cũng có thể phân tích cú pháp từ một chuỗi biểu diễn:


```python
>>> f3 = Fraction('2/3')
>>> f3
Fraction(2, 3)
```

Nó cũng có thể làm việc với các tham số (*parameter*) kiểu `float`, nhưng cách này có thể gặp vấn đề do bản chất xấp xỉ khi biểu diễn giá trị thập phân dưới dạng nhị phân bên trong máy tính.
Để tìm hiểu thêm về vấn đề biểu diễn này, hãy xem trang web [0.30000000000000004][0.30000000000000004] và mục [Số học dấu phẩy động: Các vấn đề và hạn chế][fp-issues] trong tài liệu Python.

Để có kết quả đáng tin cậy hơn khi dùng số thực dấu phẩy động với phân số, bạn có thể sử dụng method `<fraction>.limit_denominator()`.


[`.limit_denominator()`][limit_denominator] có thể nhận một tham số số nguyên nếu bạn có yêu cầu cụ thể, nhưng ngay cả giá trị mặc định (`max_denominator=1000000`) cũng hoạt động rất tốt và cho ra kết quả xấp xỉ đơn giản, chấp nhận được.

```python
>>> Fraction(1.2)
Fraction(5404319552844595, 4503599627370496)

>>> Fraction(1.2).limit_denominator()
Fraction(6, 5)
```

## Phép tính số học với phân số


Các toán tử số học thông thường ([`arithmetic operators`][operators]) `+ - * / **` đều hoạt động với phân số, giống như với các kiểu số khác.

Bạn có thể kết hợp số nguyên và các `Fraction` khác để nhận về kết quả kiểu `Fraction`.
Nếu biểu thức (*expression*) có chứa một số `float`, kết quả sẽ trả về kiểu `float` kèm theo nguy cơ mất độ chính xác.


```python
>>> Fraction(2, 3) + Fraction(1, 4) # addition
Fraction(11, 12)

>>> Fraction(2, 3) * Fraction(6, 5) # multiply fractions
Fraction(4, 5)

>>> Fraction(2, 3) * 6 / 5 # fraction with integers
Fraction(4, 5)

>>> Fraction(2, 3) * 1.2  # fraction with float -> float
0.7999999999999999

>>> Fraction(2, 3) ** 2  # exponentiation with integer
Fraction(4, 9)
```

## Chuyển đổi sang và từ phân số


Phân số rất tuyệt vời để bảo toàn độ chính xác trong các phép tính trung gian, nhưng có thể không phải là dạng bạn muốn cho đầu ra cuối cùng.

Bạn có thể lấy riêng tử số và mẫu số, hoặc lấy cả hai dưới dạng một bộ (kiểu [`tuples`][tuple] sẽ được thảo luận trong một Khái niệm sau):

```python
>>> Fraction(2, 3).numerator
2
>>> Fraction(2, 3).denominator
3
>>> Fraction(2, 3).as_integer_ratio()
(2, 3)
```

Nhiều hàm số học tiêu chuẩn khác của Python cũng trả về kết quả đúng như bạn mong đợi khi làm việc với kiểu `int` và `float`:

```python
>>> round(Fraction(11, 3))
4

>>> from math import floor, ceil
>>> floor(Fraction(11, 3))
3
>>> ceil(Fraction(11, 3))
4

>>> float(Fraction(11, 3))
3.6666666666666665
```

[fractions]: https://docs.python.org/3/library/fractions.html
[0.30000000000000004]: https://0.30000000000000004.com/
[fp-issues]: https://docs.python.org/3/tutorial/floatingpoint.html#tut-fp-issues
[tuple]: https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences

[operators]: https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex
[rational]: https://en.wikipedia.org/wiki/Rational_number
[limit_denominator]: https://docs.python.org/3/library/fractions.html
