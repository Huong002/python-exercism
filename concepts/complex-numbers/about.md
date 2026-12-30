# Giới thiệu

`Complex numbers` (số phức) không hề phức tạp.
Chúng chỉ cần một cái tên bớt đáng sợ hơn thôi.

Số phức hữu ích đến mức — đặc biệt trong kỹ thuật và khoa học — Python đưa sẵn [`complex`][complex] làm kiểu số tiêu chuẩn, bên cạnh số nguyên ([`int`s][ints]) và số thực dấu phẩy động ([`float`s][floats]).

## Cơ bản

Một giá trị `complex` trong Python về bản chất là một cặp số thực dấu phẩy động.
Vì lý do lịch sử đáng tiếc, hai số này được gọi là phần "thực" và phần "ảo".
Một lần nữa, tốt nhất bạn nên tập trung vào sự đơn giản ở bên dưới thay vì những cái tên kỳ lạ đó.

Có hai cách phổ biến để tạo số phức.

1) Hàm khởi tạo [`complex(real, imag)`][complex] nhận hai tham số (*parameter*) `float`:

```python
>>> z1 = complex(1.5, 2.0)
>>> z1
(1.5+2j)
```

Hàm khởi tạo này cũng có thể phân tích dữ liệu đầu vào dạng chuỗi.
Nó có một hạn chế khá lạ là sẽ báo lỗi nếu chuỗi chứa khoảng trắng.

```python
>>> complex('4+2j')
(4+2j)

>>> complex('4 + 2j')
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ValueError: complex() arg is a malformed string
```

2) Số phức có thể được viết dưới dạng literal `<real part> + <complex part>j`, hoặc chỉ `<complex part>j` nếu phần thực bằng không:

```python
>>> z2 = 2.0 + 1.5j
>>> z2
(2+1.5j)
```

Kết quả cuối cùng hoàn toàn giống với khi dùng hàm khởi tạo `complex()`.

Có hai quy tắc cho phần ảo của số phức:

- Nó được ký hiệu bằng `j` (không phải `i` như bạn có thể thấy trong sách giáo khoa toán).
- Chữ `j` phải đứng ngay sau một con số để Python không hiểu nhầm đó là tên biến.
Nếu cần, hãy dùng `1j`.

```python
>>> j
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'j' is not defined

>>> 1j
1j

>>> type(1j)
<class 'complex'>
```

Phần lớn kỹ sư đều hài lòng với `j`.
Đa số nhà khoa học và nhà toán học ưa chuộng ký hiệu toán học `i` cho phần _ảo_ (*imaginary*), nhưng ký hiệu đó lại trùng với chữ `i` vốn dùng để chỉ _dòng điện_ trong Kỹ thuật Điện.
Vì vậy, khi thiết kế Python, các kỹ sư điện đã thắng.

Để truy cập riêng từng phần của số phức:

```python
>>> z2.real
2.0
>>> z2.imag
1.5
```

Một trong hai phần có thể bằng không và các nhà toán học khi đó có thể gọi con số là "thuần thực" hoặc "thuần ảo".
Tuy nhiên, trong Python nó vẫn là một số phức:

```python
>>> complex(0, 1)
1j
>>> type(complex(0, 1))
<class 'complex'>

>>> complex(1, 0)
(1+0j)
```

Bạn có thể đã từng nghe rằng "`i` (hoặc `j`) là căn bậc hai của -1".

Hiện tại, điều đó chỉ có nghĩa là phần ảo _theo định nghĩa_ thoả mãn đẳng thức:

```python
1j * 1j == -1  # => True
```

Đây là một ý tưởng đơn giản nhưng lại dẫn đến nhiều hệ quả thú vị.

## Số học

Phần lớn các [`operators`][operators] dùng với float và int cũng hoạt động với số phức:

```python
>>> z1 = (1.5+2j)
>>> z2 = (2+1.5j)


>>> z1 + z2  # addition
(3.5+3.5j)

>>> z1 - z2  # subtraction
(-0.5+0.5j)

>>> z1 * z2  # multiplication
6.25j

>>> z1 / z2  # division
(0.96+0.28j)

>>> z1 ** 2  # exponentiation
(-1.75+6j)

>>> 2 ** z1  # another exponentiation
(0.5188946835878313+2.7804223253571183j)

>>> 1j ** 2  # j * j == -1
(-1+0j)
```

Việc giải thích các quy tắc nhân và chia số phức nằm ngoài phạm vi của khái niệm này (_và bạn cũng hiếm khi phải tự tính những phép đó "bằng tay"_).

Nếu muốn đào sâu chủ đề này, bất kỳ tài liệu nhập môn số phức nào trong [toán học][math-complex] hoặc [kỹ thuật điện][engineering-complex] đều có trình bày.

Ngoài ra, Exercism có bài tập thực hành `Complex Numbers`, nơi bạn có thể cài đặt một lớp số phức cùng các phép toán này từ những nguyên lý cơ bản.

Phép chia nguyên ___không___ thể thực hiện trên số phức, nên các toán tử `//`, `%` và hàm `divmod()` sẽ báo lỗi với kiểu số phức.

Có hai hàm được cài đặt sẵn cho các kiểu số rất hữu ích khi làm việc với số phức:

- `<complex number>.conjugate()` đơn giản là đổi dấu phần ảo của số phức (_từ + sang - hoặc ngược lại_).
    - Do cách hoạt động của phép nhân số phức, hàm này hữu ích hơn bạn tưởng nhiều.
- `abs(<complex number>)` được đảm bảo trả về một số thực không có phần ảo.

```python
>>> z1
(1.5+2j)

>>> z1.conjugate() # flip the z1.imag sign
(1.5-2j)

>>> abs(z1) # sqrt(z1.real ** 2 + z1.imag ** 2)
2.5
```

## Module `cmath`

Thư viện chuẩn (*standard library*) của Python có module [`math`][math-module] chứa đầy đủ tính năng hữu ích để làm việc với số thực.

Nó cũng có một module tương đương là [`cmath`][cmath] dành cho số phức.

Chúng tôi khuyến khích bạn đọc qua module này và tự thử nghiệm; các nhóm chính bao gồm:

- Chuyển đổi giữa toạ độ Descartes và toạ độ cực,
- Các hàm mũ và logarit,
- Các hàm lượng giác,
- Các hàm hyperbolic,
- Các hàm phân loại, và
- Các hằng số hữu ích.

Dưới đây là ví dụ sử dụng một số hằng số:

```python
>>> import cmath

>>> euler = cmath.exp(1j * cmath.pi) # Euler's equation

>>> euler.real
-1.0
>>> round(euler.imag, 15) # round to 15 decimal places
0.0
```

Như vậy một biểu thức (*expression*) đơn giản với ba trong số những hằng số quan trọng nhất của tự nhiên `e`, `i` (hoặc `j`) và `pi` cho ra kết quả `-1`.
Một số người tin rằng đây là kết quả đẹp nhất trong toàn bộ toán học.
Nó có từ khoảng năm 1740.

-----

## Phần tuỳ chọn: Hỏi đáp về số phức

Bạn có thể bỏ qua phần này nếu không quan tâm.

### Đây chẳng phải là một mảng toán học thuần tuý mới mẻ kỳ lạ sao?

Nó từng lạ lẫm và mới mẻ vào thế kỷ 16.

500 năm sau, nó trở thành trọng tâm của phần lớn các ngành kỹ thuật và khoa học tự nhiên.

### Tại sao người ta lại dùng số phức?

Hoá ra số phức là cách đơn giản nhất để mô tả bất cứ thứ gì quay hoặc mang tính chất sóng.
Vì vậy chúng được dùng rộng rãi trong kỹ thuật điện, xử lý âm thanh, vật lý, trò chơi điện tử và điều hướng — mới chỉ kể vài ứng dụng.

Bạn có thể nhìn thấy những thứ đang quay.
Số phức có thể không làm thế giới quay tròn, nhưng chúng tuyệt vời trong việc giải thích _điều gì xảy ra_ khi thế giới quay: hãy nhìn bất kỳ ảnh vệ tinh nào của một cơn bão lớn.

Ít trực quan hơn, âm thanh có tính sóng, ánh sáng có tính sóng, tín hiệu vô tuyến có tính sóng, và ngay cả nền kinh tế của quốc gia bạn ít nhất cũng phần nào mang tính sóng.

Phần lớn việc xử lý sóng này có thể làm bằng hàm lượng giác (`sin()` và `cos()`), nhưng cách đó sẽ nhanh chóng trở nên rắc rối.

Hàm mũ phức dễ làm việc hơn ___rất nhiều___.

### Nhưng tôi đâu cần số phức!

Điều đó chỉ đúng nếu bạn đang sống trong hang động và tự hái lượm thức ăn.

Nếu bạn đang đọc dòng này trên bất kỳ loại màn hình nào, bạn hoàn toàn đang phụ thuộc vào những tiến bộ hữu ích của thế kỷ 20 được tạo ra nhờ số phức.

1. __Chip bán dẫn__.
    - Chúng hoàn toàn vô nghĩa trong vật lý cổ điển và chỉ có thể giải thích (cũng như thiết kế) bằng cơ học lượng tử (QM).
    - Trong cơ học lượng tử, mọi thứ về bản chất đều mang giá trị phức. (_mọi thứ tận gốc đều là hàm sóng_)

2. __Thuật toán Biến đổi Fourier nhanh (FFT)__.
    - FFT là một ứng dụng của số phức và có mặt trong _mọi thứ_ liên quan đến truyền âm thanh, xử lý âm thanh, hình ảnh và video.
    - MP3 và các định dạng âm thanh khác dùng FFT để nén, giúp lưu trữ nhiều âm thanh hơn trong không gian nhỏ hơn.
    - Chuẩn nén JPEG và video MP4, cùng nhiều định dạng ảnh và video khác, cũng dùng FFT để nén.
    - FFT còn được triển khai trong các bộ lọc số giúp trạm phát sóng di động tách riêng tín hiệu điện thoại của bạn khỏi mọi người khác.

Vì vậy, có thể bạn đang sử dụng công nghệ dựa trên các phép tính số phức hàng nghìn lần mỗi giây.

[complex]: https://docs.python.org/3/library/functions.html#complex
[cmath]: https://docs.python.org/3/library/cmath.html
[operators]: https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex
[math-module]: https://docs.python.org/3/library/math.html
[math-complex]: https://www.nagwa.com/en/videos/143121736364/
[engineering-complex]: https://www.khanacademy.org/science/electrical-engineering/ee-circuit-analysis-topic/ee-ac-analysis/v/ee-complex-numbers
[ints]: https://docs.python.org/3/library/functions.html#int
[floats]: https://docs.python.org/3/library/functions.html#float
