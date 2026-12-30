<a id="introduction"></a>
# Giới thiệu

Ở tầng phần cứng, [transistor chỉ có thể bật hoặc tắt][how-transistors-work]: hai trạng thái mà theo truyền thống chúng ta biểu diễn bằng `1` và `0`.
Đây là các [`binary digits`][binary-digits], được viết tắt là [`bits`][bits].
Việc hiểu rõ `bits` và `binary` đặc biệt quan trọng đối với lập trình viên hệ thống làm việc với các ngôn ngữ bậc thấp.
Tuy nhiên, trong phần lớn lịch sử điện toán, ưu tiên của lập trình là tìm ra những cách ngày càng tinh vi hơn để _trừu tượng hoá_ (*abstract away*) thực tế nhị phân này.


Trong Python (và nhiều [ngôn ngữ lập trình bậc cao][high-level-language] khác), chúng ta làm việc với `int`, `float`, `string` và các _kiểu_ được định nghĩa khác, bao gồm cả định dạng âm thanh và video.
Các thành phần nội bộ của Python sẽ đảm nhận việc (_cuối cùng_) dịch toàn bộ dữ liệu bậc cao sang bit.


Dù vậy, việc sử dụng [bitwise-operators][python-bitwise-operators] và [phép toán bitwise][python-bitwise-operations] đôi khi mang lại lợi thế đáng kể về tốc độ và hiệu quả bộ nhớ, ngay cả trong một ngôn ngữ bậc cao như Python.

[high-level-language]: https://en.wikipedia.org/wiki/High-level_programming_language
[how-transistors-work]: https://www.build-electronic-circuits.com/how-transistors-work/
[binary-digits]: https://www.khanacademy.org/computing/computers-and-internet/xcae6f4a7ff015e7d:digital-information/xcae6f4a7ff015e7d:binary-numbers/v/the-binary-number-system
[bits]: https://en.wikipedia.org/wiki/Bit
[python-bitwise-operations]: https://docs.python.org/3/reference/expressions.html#binary-bitwise-operations
[python-bitwise-operators]: https://docs.python.org/3/reference/expressions.html#binary-arithmetic-operations
