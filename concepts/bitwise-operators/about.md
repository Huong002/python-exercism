# Giới thiệu

Ở tầng phần cứng, các transistor chỉ có thể bật hoặc tắt: hai trạng thái mà chúng ta thường biểu diễn bằng `1` và `0`.
Đây chính là các [`binary digits`][binary-digits], viết tắt là [`bits`][bits].
Việc nắm rõ `bits` và `binary` đặc biệt quan trọng đối với lập trình viên hệ thống làm việc ở các ngôn ngữ bậc thấp.

Tuy nhiên, trong phần lớn lịch sử ngành máy tính, ưu tiên của lập trình là tìm ra những cách ngày càng tinh vi hơn để _trừu tượng hoá_ (*abstraction*) thực tại nhị phân này.
Trong Python (và nhiều [ngôn ngữ lập trình bậc cao][high-level-language] khác), chúng ta làm việc với `int`, `float`, `string` cùng các _kiểu dữ liệu_ (*data type*) được định nghĩa khác, thậm chí cả định dạng âm thanh và video.
Chúng ta để phần nội bộ của Python tự lo việc (cuối cùng) chuyển đổi mọi thứ về bit.

Dù vậy, việc sử dụng [toán tử bitwise][python-bitwise-operators] và [phép toán bitwise][python-bitwise-operations] đôi khi vẫn mang lại lợi thế đáng kể về tốc độ và hiệu quả bộ nhớ, ngay cả trong ngôn ngữ bậc cao như Python.


## Nhập và hiển thị số nhị phân

Không có gì ngạc nhiên khi Python tương tác với người dùng bằng số thập phân, nhưng lập trình viên có thể ghi đè mặc định này.
Trên thực tế, Python sẵn sàng nhận một `int` ở định dạng `binary`, `hexadecimal` hoặc `octal`, và thực hiện các phép toán số học giữa chúng một cách bình thường.
Để biết thêm chi tiết, bạn có thể xem lại concept [concept:python/binary-octal-hexadecimal]().

Số nhị phân được nhập với tiền tố `0b`, tương tự `0x` dùng cho hệ thập lục phân (_số hex là cách viết gọn để biểu diễn các nhóm 4 bit_), và `oct` cho số bát phân.

Có nhiều cách để chuyển số nguyên thành chuỗi nhị phân, khác nhau ở chỗ chúng có bao gồm tiền tố `0b` hay không và có hỗ trợ thêm số 0 ở bên trái hay không:


```python
# Binary entry.
>>> 0b10111
23

# Converting an int display to binary string, with prefix.
>>> bin(23)  
'0b10111'

>>> number = 23

# Binary without prefix, padded to 8 digits.
>>> format(number, '08b')  
'00010111'

# Same format, but using an f-string.
>>> f"{number} in decimal is {number:08b} in binary and {number:x} in hex" 
'23 in decimal is 00010111 in binary and 17 in hex'
```


## [`Bitwise Logic`][python-bitwise-operations]

Trong concept [concept:python/bools](), chúng ta đã thảo luận về các _toán tử logic_ `and`, `or` và `not` được dùng với các giá trị Boolean (_`True` và `False`_).
Các quy tắc logic tương tự cũng được áp dụng khi làm việc với bit.

Tuy nhiên, các toán tử bitwise tương ứng của toán tử logic gồm `&` (_and_), `|` (_or_), `~` (_not_), và `^` (_[XOR][xor]_) được áp dụng lên từng _bit_ trong biểu diễn nhị phân, coi `1` là `True` ("bật") và `0` là `False` ("tắt").
Một ví dụ với toán tử bitwise `&` sẽ giúp điều này rõ ràng hơn:


```python
>>> x = 0b01100110
>>> y = 0b00101010

>>> format(x & y, '08b')
'00100010'
```

Chỉ những vị trí có giá trị `1` ở _**cả hai**_ số đầu vào mới được đặt thành `1` ở đầu ra.

Toán tử bitwise `&` thường được dùng để tách riêng từng bit trong một tập nén các giá trị `True`/`False`, chẳng hạn như các tuỳ chỉnh người dùng trong ứng dụng.
Điều này cho phép giá trị của từng bit riêng lẻ điều khiển logic chương trình:


```python
>>> number = 0b0110
>>> number & 0b0001 > 0
False

>>> number & 0b0010 > 0
True
```


Với toán tử bitwise `|` (or), bit đầu ra được đặt thành `1` nếu có giá trị `1` ở _**một trong hai**_ đầu vào:


```python
>>> x = 0b01100110
>>> y = 0b00101010

>>> format(x | y, '08b')
'01101110'
```


Với toán tử `^` cho phép **or** loại trừ bitwise (xor), đầu ra được đặt thành `1` nếu bit đó xuất hiện ở _**một trong hai**_ đầu vào _**nhưng không phải cả hai**_.
Ký hiệu này có thể quen thuộc từ concept [concept:python/sets](), nơi nó được dùng cho _hiệu đối xứng_ của `set`, vốn giống hệt [phép xor áp dụng cho tập hợp][symmetric-difference].
Nếu phép xor `^` nghe có vẻ lạ, bạn hãy biết rằng đây là [phép toán phổ biến nhất trong mật mã học][xor-cipher].


```python
>>> x = 0b01100110
>>> y = 0b00101010

>>> format(x ^ y, '08b')
'01001100'
```


Cuối cùng là toán tử `~` (_ký tự [tilde][tilde]_), một phép bitwise `not` nhận một đầu vào duy nhất và _**đảo ngược toàn bộ các bit**_, có thể cho kết quả không như bạn mong đợi!
Mỗi bit `1` trong biểu diễn sẽ đổi thành `0`, và ngược lại.
Hãy xem phần dưới đây để biết chi tiết.


## Số âm và biểu diễn nhị phân

Trong biểu diễn thập phân, chúng ta phân biệt số dương và số âm bằng dấu `+` hoặc `-` ở bên trái các chữ số.
Việc dùng các ký hiệu này ở mức nhị phân tỏ ra kém hiệu quả cho tính toán số và gây ra vấn đề là `+0` không giống `-0`.

Thay vì dùng `-` và `+`, mọi máy tính hiện đại đều sử dụng biểu diễn [`two's complement`][twos-complement] (bù hai) cho số âm, ngay ở cấp độ chip silicon.
Điều này có nghĩa là mọi bit đều được đảo ngược và một số được _**hiểu là số âm**_ nếu bit ngoài cùng bên trái (còn gọi là "bit có trọng số cao nhất", hay MSB) là `1`.
Số dương có bit MSB là `0`.
Cách biểu diễn này có ưu điểm là chỉ có duy nhất một phiên bản số không, giúp lập trình viên không phải xử lý riêng `-0` và `+0`.

Cách biểu diễn số âm và số dương này tạo ra một điểm phức tạp đối với Python: trong nhân ngôn ngữ không có các khái niệm số nguyên kích thước cố định như `int32` hay `int64`.
Trong Python hiện đại, các `int` có kích thước không giới hạn (_chỉ giới hạn bởi năng lực phần cứng_), và một số âm hoặc số đã đảo bit (_về mặt lý thuyết_) có vô số bit `1` ở bên trái, giống như số dương có vô số bit `0`.

Điều này khiến việc đưa ra một ví dụ trực quan cho `bitwise not` trở nên khó khăn:

```python
>>> x = 0b01100110
>>> format(x, '08b')
'01100110'

# This is a negative binary (not twos-complement display).
>>> format(~x, '08b')
'-1100111'  

 # Decimal representation.
>>> x
102

# Using the Bitwise not, with an unintuitive result.
>>> ~x
-103
```

Đây **không phải** là `0b10011001` mà chúng ta thường thấy ở các ngôn ngữ có số nguyên kích thước cố định.

Toán tử `~` chỉ hoạt động như mong đợi với các kiểu byte hoặc số nguyên _**không dấu**_, hoặc với các kiểu số nguyên có kích thước cố định.
Các kiểu số này được hỗ trợ trong các package bên thứ ba như [`NumPy`][numpy], [`pandas`][pandas] và [`sympy`][sympy], chứ không có trong Python cốt lõi.

Trên thực tế, lập trình viên Python thường chỉ sử dụng `&`, `|`, `^` và các toán tử dịch bit mô tả bên dưới với số dương.
Các phép toán bitwise với số âm ít phổ biến hơn nhiều.
Một kỹ thuật là cộng thêm [`2**32 (or 1 << 32)`][unsigned-int-python] vào giá trị âm để biến `int` thành số không dấu, nhưng cách này khá khó quản lý.
Một hướng khác là làm việc với module [`ctypes`][ctypes-module] và dùng các kiểu số nguyên theo phong cách C, nhưng cách này cũng cồng kềnh không kém.


## [`Shift operators`][bitwise-shift-operators]

Toán tử dịch trái `x << y` di chuyển tất cả các bit trong `x` sang trái `y` vị trí và điền số 0 vào các chỗ trống mới.
Lưu ý rằng về mặt số học, thao tác này tương đương với việc nhân số đó với `(2**y)`.

Toán tử dịch phải `x >> y` làm điều ngược lại.
Về mặt số học, thao tác này tương đương với phép chia lấy nguyên `x // (2**y)`.

Hãy nhớ lại phần trước về số âm và những cạm bẫy khi dịch bit số âm trong Python.


```python
>>> x = 8
>>> format(x, '08b')
'00001000'

# A left bit shift. 
>>> x << 2  
32

>>> format(x << 2, '08b')
'00100000'

# A right bit shift. 
>>> format(x >> 2, '08b')
'00000010'
```

[binary-digits]: https://www.khanacademy.org/computing/computers-and-internet/xcae6f4a7ff015e7d:digital-information/xcae6f4a7ff015e7d:binary-numbers/v/the-binary-number-system
[bits]: https://en.wikipedia.org/wiki/Bit
[bitwise-shift-operators]: https://docs.python.org/3/reference/expressions.html#shifting-operations
[ctypes-module]: https://docs.python.org/3/library/ctypes.html#module-ctypes
[high-level-language]: https://en.wikipedia.org/wiki/High-level_programming_language
[numpy]: https://numpy.org/doc/stable/user/basics.types.html
[pandas]: https://pandas.pydata.org/docs/reference/arrays.html#nullable-integer
[python-bitwise-operations]: https://docs.python.org/3/reference/expressions.html#binary-bitwise-operations
[python-bitwise-operators]: https://docs.python.org/3/reference/expressions.html#binary-arithmetic-operations
[symmetric-difference]: https://math.stackexchange.com/questions/84184/relation-between-xor-and-symmetric-difference#:~:text=It%20is%20the%20same%20thing,they%20are%20indeed%20the%20same.
[sympy]: https://docs.sympy.org/latest/modules/codegen.html#predefined-types
[tilde]: https://en.wikipedia.org/wiki/Tilde
[twos-complement]: https://en.wikipedia.org/wiki/Two%27s_complement
[unsigned-int-python]: https://stackoverflow.com/a/20768199
[xor-cipher]: https://en.wikipedia.org/wiki/XOR_cipher
[xor]: https://stackoverflow.com/a/2451393
