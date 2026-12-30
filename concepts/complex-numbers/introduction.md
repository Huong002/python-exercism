<a id="introduction"></a>
# Giới thiệu

`Complex numbers` (số phức) không hề phức tạp.
Chúng chỉ cần một cái tên bớt đáng sợ hơn thôi.

Chúng hữu ích đến mức — đặc biệt trong kỹ thuật và khoa học — Python đưa [`complex`][complex] vào làm một kiểu số tiêu chuẩn, bên cạnh số nguyên ([`int`s][ints]) và số thực dấu phẩy động ([`float`s][floats]).

Một giá trị `complex` trong Python về bản chất là một cặp số dấu phẩy động:

```python
>>> my_complex = 5.443+6.77j
(5.443+6.77j)
```

Chúng được gọi là phần "thực" và phần "ảo".
Bạn có thể đã nghe nói "`i` (hoặc `j`) là căn bậc hai của -1".
Hiện tại, điều đó chỉ có nghĩa là phần ảo _theo định nghĩa_ thoả mãn đẳng thức `1j * 1j == -1`.
Đây là một ý tưởng đơn giản, nhưng dẫn đến nhiều hệ quả toán học thú vị.

Trong Python, phần "ảo" được ký hiệu bằng `j` (_không phải `i` như trong sách giáo khoa toán_), và `j` phải đứng ngay sau một chữ số để Python không hiểu nhầm nó là tên biến:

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

Có hai cách phổ biến để tạo số phức.

1) Hàm khởi tạo [`complex(real, imag)`][complex] nhận hai tham số (*parameter*) `float`:

    ```python
    >>> z1 = complex(1.5, 2.0)
    >>> z1
    (1.5+2j)
    ```

    Hàm khởi tạo này cũng có thể phân tích chuỗi đầu vào.
    Tuy nhiên, nó có một hạn chế kỳ lạ là sẽ báo lỗi nếu chuỗi chứa khoảng trắng.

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

    Kết quả cuối cùng giống hệt như khi dùng hàm khởi tạo `complex()`.

<a id="arithmetic"></a>
## Số học

Hầu hết các [`operators`][operators] dùng với float và int cũng hoạt động với số phức.

Phép chia lấy nguyên _**không**_ thực hiện được trên số phức, vì vậy các toán tử `//`, `%` và hàm `divmod()` sẽ báo lỗi với kiểu số phức.

Việc giải thích các quy tắc nhân và chia số phức nằm ngoài phạm vi khái niệm này (_và bạn cũng ít khi phải tự thực hiện các phép tính đó bằng tay_).

Bất kỳ tài liệu giới thiệu nào về số phức trong [toán học][math-complex] hoặc [kỹ thuật điện][engineering-complex] đều sẽ trình bày các trường hợp này nếu bạn muốn tìm hiểu sâu hơn.

Thư viện chuẩn (*standard library*) Python có module [`math`][math-module] chứa nhiều chức năng hữu ích cho số thực, còn module [`cmath`][cmath] là bản tương đương để làm việc với số phức.

[cmath]: https://docs.python.org/3/library/cmath.html
[complex]: https://docs.python.org/3/library/functions.html#complex
[engineering-complex]: https://www.khanacademy.org/science/electrical-engineering/ee-circuit-analysis-topic/ee-ac-analysis/v/ee-complex-numbers
[floats]: https://docs.python.org/3/library/functions.html#float
[ints]: https://docs.python.org/3/library/functions.html#int
[math-complex]: https://www.nagwa.com/en/videos/143121736364/
[math-module]: https://docs.python.org/3/library/math.html
[operators]: https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex
