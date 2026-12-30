# Giới thiệu

Module [`fractions`][fractions] cho phép chúng ta tạo và làm việc với [`rational numbers`][rational] (số hữu tỉ): các phân số có tử số nguyên chia cho mẫu số nguyên.
Ví dụ, chúng ta có thể lưu `2/3` dưới dạng phân số chính xác thay vì giá trị `float` xấp xỉ `0.6666...`.

Khác với số `int`, `float`, và `complex`, phân số không có dạng literal.
Tuy nhiên, hàm khởi tạo phân số khá linh hoạt.

Dễ thấy nhất là nó có thể nhận hai số nguyên làm đối số (*argument*).
Các thừa số chung được tự động loại bỏ, đưa phân số về dạng "tối giản" (_các số nguyên nhỏ nhất biểu diễn chính xác phân số đó_):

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

Hàm khởi tạo phân số cũng có thể phân tích biểu diễn chuỗi (*string*):

```python
>>> f3 = Fraction('2/3')
>>> f3
Fraction(2, 3)
```

Phân số cũng có thể làm việc với tham số (*parameter*) `float`, nhưng điều này có thể gặp vấn đề do bản chất xấp xỉ khi biểu diễn giá trị thập phân dưới dạng nhị phân trong bộ nhớ.
Để tìm hiểu thêm về vấn đề biểu diễn này, xem trang web [0.30000000000000004][0.30000000000000004] và [Floating Point Arithmetic: Issues and Limitations][fp-issues] trong tài liệu Python.

Để có kết quả đáng tin cậy hơn khi dùng `float` với phân số, bạn có thể dùng method `<fraction>.limit_denominator()`.


## Phép tính số học với phân số

Các toán tử số học quen thuộc ([`arithmetic operators`][operators]) `+ - * / **` đều hoạt động với phân số giống như các kiểu số khác.

Số nguyên và các đối tượng `Fraction` khác có thể tham gia vào biểu thức (*expression*) và trả về kết quả `Fraction`.
Nếu biểu thức có chứa `float`, kết quả trả về sẽ là `float` và có khả năng bị mất độ chính xác:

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

Nhiều hàm số học chuẩn trong Python cũng trả về kết quả giống như khi bạn làm việc với kiểu `int` và `float`:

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

[0.30000000000000004]: https://0.30000000000000004.com/
[fp-issues]: https://docs.python.org/3/tutorial/floatingpoint.html#tut-fp-issues
[fractions]: https://docs.python.org/3/library/fractions.html
[operators]: https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex
[rational]: https://en.wikipedia.org/wiki/Rational_number
