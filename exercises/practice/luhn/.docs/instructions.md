# Hướng dẫn

Xác định xem một số có hợp lệ theo [công thức Luhn][luhn] hay không.

Số đó sẽ được cung cấp dưới dạng một chuỗi (*string*).

<a id="validating-a-number"></a>
## Kiểm tra tính hợp lệ của một số

Chuỗi có độ dài bằng 1 hoặc nhỏ hơn là không hợp lệ.
Khoảng trắng được phép xuất hiện trong đầu vào, nhưng cần được loại bỏ trước khi kiểm tra.
Mọi ký tự không phải chữ số khác đều không được phép.

<a id="examples"></a>
## Ví dụ

<a id="valid-credit-card-number"></a>
### Số thẻ tín dụng hợp lệ

Số cần kiểm tra là `4539 3195 0343 6467`.

Bước đầu tiên của thuật toán Luhn là bắt đầu từ cuối số và nhân đôi mỗi chữ số thứ hai, tính từ chữ số thứ hai từ phải sang trái.

```text
4539 3195 0343 6467
↑ ↑  ↑ ↑  ↑ ↑  ↑ ↑  (double these)
```

Nếu kết quả nhân đôi một chữ số lớn hơn 9, chúng ta trừ 9 khỏi kết quả đó.
Chúng ta thu được:

```text
8569 6195 0383 3437
```

Cuối cùng, chúng ta tính tổng tất cả các chữ số.
Nếu tổng chia hết cho 10, số ban đầu là hợp lệ.

```text
8 + 5 + 6 + 9 + 6 + 1 + 9 + 5 + 0 + 3 + 8 + 3 + 3 + 4 + 3 + 7 = 80
```

80 chia hết cho 10, vì vậy số `4539 3195 0343 6467` là hợp lệ!

<a id="invalid-canadian-sin"></a>
### Số SIN Canada không hợp lệ

Số cần kiểm tra là `066 123 478`.

Chúng ta bắt đầu từ cuối số và nhân đôi mỗi chữ số thứ hai, tính từ chữ số thứ hai từ phải sang trái.

```text
066 123 478
 ↑  ↑ ↑  ↑  (double these)
```

Nếu kết quả nhân đôi một chữ số lớn hơn 9, chúng ta trừ 9 khỏi kết quả đó.
Chúng ta thu được:

```text
036 226 458
```

Chúng ta tính tổng các chữ số:

```text
0 + 3 + 6 + 2 + 2 + 6 + 4 + 5 + 8 = 36
```

36 không chia hết cho 10, vì vậy số `066 123 478` không hợp lệ!

[luhn]: https://en.wikipedia.org/wiki/Luhn_algorithm
