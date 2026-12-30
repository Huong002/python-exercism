# Giới thiệu

## Kiểu số

Có ba loại số dựng sẵn khác nhau trong Python: `ints`, `floats` và `complex`.
Tuy nhiên, trong bài tập này bạn sẽ chỉ làm việc với `ints` và `floats`.

### `ints`

`ints` là các số nguyên, ví dụ như `1234`, `-10`, `20201278`.

Số nguyên trong Python có [độ chính xác tuỳ ý][arbitrary-precision] — số lượng chữ số chỉ bị giới hạn bởi bộ nhớ khả dụng của máy tính chạy chương trình.

### `floats`

`floats` là các số có phần thập phân, ví dụ như `0.0`, `3.14`, `-9.01`.

Số dấu phẩy động (*floating point number*) thường được Python cài đặt bằng kiểu `double` trong C (_độ chính xác 15 chữ số thập phân_), nhưng cách biểu diễn có thể thay đổi tuỳ theo hệ thống máy chủ và các chi tiết cài đặt khác.
Điều này có thể gây ra vài kết quả bất ngờ khi làm việc với `float`, nhưng vẫn "đủ tốt" cho đa số tình huống.

Bạn có thể xem thêm chi tiết và thảo luận ở các tài nguyên sau:

- [Tài liệu về kiểu số trong Python][numeric-type-docs]
- [Hướng dẫn Python (The Python Tutorial)][floating point math]
- [Tài liệu về hàm dựng sẵn `int()`][`int()` built in]
- [Tài liệu về hàm dựng sẵn `float()`][`float()` built in]
- [0.30000000000000004.com][0.30000000000000004.com]

## Phép toán số học

Python hỗ trợ đầy đủ các phép toán số học giữa `ints` và `floats`.
Python sẽ chuyển đổi số có kiểu hẹp hơn sang kiểu rộng hơn tương ứng khi dùng với các toán tử số học hai ngôi (`+`, `-`, `*`, `/`, `//` và `%`).

Python xem `ints` hẹp hơn `floats`.
Vì vậy, chỉ cần có một `float` trong biểu thức (*expression*) là kết quả chắc chắn cũng sẽ là `float`.
Tuy nhiên, khi thực hiện phép chia `/`, kết quả sẽ luôn là `float`, ngay cả khi cả hai toán hạng đều là số nguyên.

```python
# The int is widened to a float here, and a float type is returned.
>>> 3 + 4.0
7.0
>>> 3 * 4.0
12.0
>>> 3 - 2.0
1.0
# Division always returns a float.
>>> 6 / 2
3.0
>>> 7 / 4
1.75
# Calculating remainders.
>>> 7 % 4
3
>>> 2 % 4
2
>>> 12.75 % 3
0.75
```

Nếu cần kết quả là số nguyên, bạn có thể dùng toán tử `//` để cắt bỏ phần thập phân của kết quả.

```python
>>> 6 // 2
3
>>> 7 // 4
1
```

Để chuyển đổi một `float` sang số nguyên, bạn có thể dùng `int()`.
Để chuyển đổi một số nguyên sang `float`, bạn có thể dùng `float()`.

```python
>>> int(6 / 2)
3
>>> float(1 + 2)
3.0
```

[0.30000000000000004.com]: https://0.30000000000000004.com/
[`float()` built in]: https://docs.python.org/3/library/functions.html#float
[`int()` built in]: https://docs.python.org/3/library/functions.html#int
[arbitrary-precision]: https://en.wikipedia.org/wiki/Arbitrary-precision_arithmetic#:~:text=In%20computer%20science%2C%20arbitrary%2Dprecision,memory%20of%20the%20host%20system.
[floating point math]: https://docs.python.org/3.9/tutorial/floatingpoint.html
[numeric-type-docs]: https://docs.python.org/3/library/stdtypes.html#typesnumeric
