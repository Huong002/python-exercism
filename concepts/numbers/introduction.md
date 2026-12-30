# Giới thiệu

Python có ba kiểu số dựng sẵn khác nhau: số nguyên ([`int`][int]), số dấu phẩy động ([`float`][float]) và số phức ([`complex`][complex]).
Phân số ([`fractions.Fraction`][fractions]) và số thập phân chính xác ([`decimal.Decimal`][decimals]) cũng có sẵn thông qua việc import từ thư viện chuẩn (*standard library*).

Các số nguyên bao gồm hệ thập lục phân ([_`hex()`_][hex]), hệ bát phân ([_`oct()`_][oct]) và hệ nhị phân ([_`bin()`_][bin]) **không có** phần thập phân cũng được nhận diện là `ints`.

Python hỗ trợ đầy đủ các phép toán số học giữa những kiểu số khác nhau này, và sẽ tự động chuyển đổi kiểu số hẹp hơn sang kiểu số rộng hơn tương ứng khi dùng với các toán tử số học nhị phân (`+`, `-`, `*`, `/`, `//` và `%`).


[bin]: https://docs.python.org/3/library/functions.html#bin
[complex]: https://docs.python.org/3/library/functions.html#complex
[decimals]: https://docs.python.org/3/library/decimal.html#module-decimal
[float]: https://docs.python.org/3/library/functions.html#float
[fractions]: https://docs.python.org/3/library/fractions.html
[hex]: https://docs.python.org/3/library/functions.html#hex
[int]: https://docs.python.org/3/library/functions.html#int
[oct]: https://docs.python.org/3/library/functions.html#oct
