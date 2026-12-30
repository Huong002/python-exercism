# Chung

[Hướng dẫn so sánh trong Python][python comparisons tutorial] và [các ví dụ so sánh trong Python][python comparisons examples] là phần giới thiệu rất tốt bao quát nội dung của bài tập này.

## 1. Tính giá trị của một lá bài

- Bạn có thể dùng toán tử so sánh bằng `==` để kiểm tra xem một lá bài có phải lá Át không: `card == 'A'`.
- Bạn có thể dùng toán tử chứa `in` để kiểm tra xem một chuỗi con có nằm trong chuỗi lớn hơn không: `'Q' in 'KJQ'`.
- Bạn có thể dùng [hàm khởi tạo `int`][int constructor] để chuyển đổi một `str` biểu diễn số `int` sang `int`: `int('13')`.

## 2. Xác định lá bài có giá trị cao hơn

- Sau khi định nghĩa hàm `value_of_card`, bạn có thể gọi nó từ các hàm khác.
- Bạn có thể dùng các toán tử so sánh giá trị `>` và `<` để xác định lá bài nào _lớn hơn_ hoặc _nhỏ hơn_ một giá trị cho trước: `3 < 12`.
- Bạn có thể dùng toán tử so sánh bằng `==` để xác định hai giá trị có bằng nhau không.

## 3. Tính giá trị của lá Át

- Sau khi định nghĩa hàm `value_of_card`, bạn có thể gọi nó từ các hàm khác.
- Bạn có thể dùng toán tử so sánh thứ tự `>` để quyết định hướng xử lý phù hợp ở đây.

## 4. Xác định bài Blackjack

- Hãy nhớ rằng bạn có thể dùng [cú pháp `if`/`elif`/`else`][if syntax] để xử lý các tổ hợp lá bài khác nhau.
- Bạn có thể nối chuỗi CẢ toán tử so sánh lẫn toán tử boolean một cách _tuỳ ý_: `y < z < x` hoặc `(y or z) and (x or z)`.
- Bạn có thể tái sử dụng hàm `value_of_card` đã triển khai.

## 5. Tách đôi

- Bạn có thể tái sử dụng hàm `value_of_card` đã triển khai.
- Bạn có thể xử lý riêng trường hợp `A` (khi có ít nhất một lá bài là Át).

## 6. Cược gấp đôi

- Một lá `A` được tính là 11 sẽ không bao giờ cho phép cược gấp đôi nếu trên tay có hai lá bài.
- Từ điểm trên, bạn _nên_ tái sử dụng được hàm `value_of_card` đã triển khai.
- Bạn có thể nối chuỗi các toán tử so sánh một cách _tuỳ ý_: `y < z < x`.
- Bạn có thể dùng [biểu thức điều kiện (*conditional expression*)][conditional expression] (_đôi khi gọi là "toán tử ba ngôi"_)
  để rút gọn các câu lệnh `if`/`else` đơn giản: `13 if letter == 'M' else 3`.

[conditional expression]: https://docs.python.org/3/reference/expressions.html#conditional-expressions
[if syntax]: https://docs.python.org/3/tutorial/controlflow.html#if-statements
[int constructor]: https://docs.python.org/3/library/functions.html#int
[python comparisons examples]: https://www.tutorialspoint.com/python/comparison_operators_example.htm
[python comparisons tutorial]: https://docs.python.org/3/reference/expressions.html#comparisons
