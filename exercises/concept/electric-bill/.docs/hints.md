# Tổng quan

Hãy nhớ rằng bạn luôn có thể tái sử dụng hoặc gọi các hàm đã hoàn thành trước đó khi viết các hàm mới.

## 1. Tính số giờ dư

- Bài này xoay quanh việc tính _phần dư_ còn lại sau phép chia nguyên.
- Hãy xem qua [`divmod()`][divmod] và tìm một toán tử làm việc tương tự.

## 2. Tính giá trị kW

- Hãy nhớ truyền cho [`round()`][round] số lượng _chữ số thập phân_, nếu không bạn sẽ nhận lại một số nguyên.

## 3. Tính giá trị kWh

- Kết quả khi chia một `int` cho một `float` luôn là một `float`.
- Để chỉ lấy giá trị nguyên từ phép chia, hãy dùng [_phép chia lấy phần nguyên_ (floor division)][floor], phép này sẽ cắt bỏ phần thập phân.

## 4. Tính hiệu suất

- Kết quả khi chia một `int` cho một `float` luôn là một `float`.

## 5. Tính chi phí

- Sẽ rất tiện nếu bạn _tái sử dụng_ hoặc gọi lại các hàm khác đã hoàn thành ở đây.
- Kết quả khi chia một `int` cho một `float` luôn là một `float`.

[divmod]: https://docs.python.org/3/library/functions.html#divmod
[floor]: https://docs.python.org/3/glossary.html#term-floor-division
[round]: https://docs.python.org/3/library/functions.html#round
