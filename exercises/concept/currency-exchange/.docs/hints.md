# Gợi ý

## Tổng quan

- [Hướng dẫn Python về số][python-numbers-tutorial] và [các kiểu số trong Python][python-numeric-types] là phần giới thiệu tuyệt vời.

## 1. Ước tính giá trị sau khi đổi tiền

- Bạn có thể dùng [toán tử chia][division-operator] để lấy giá trị tiền tệ sau khi quy đổi.

## 2. Tính tiền còn lại sau khi đổi tiền

- Bạn có thể dùng [toán tử trừ][subtraction-operator] để lấy số tiền thừa.

## 3. Tính giá trị các tờ tiền

- Bạn có thể dùng [toán tử nhân][multiplication-operator] để tính tổng giá trị các tờ tiền.

## 4. Tính số lượng tờ tiền

- Bạn cần chia `amount` cho `denomination`.
- Bạn cần ép kiểu sang `int` để lấy chính xác số tờ tiền nguyên.
- Để loại bỏ phần thập phân khỏi một `float`, bạn có thể chuyển nó sang `int`.

  **Lưu ý:** Toán tử `//` cũng thực hiện phép chia lấy phần nguyên.
  Nhưng nếu toán hạng có kiểu `float`, kết quả vẫn sẽ là `float`.

## 5. Tính phần tiền lẻ còn lại sau khi đổi sang tờ tiền

- Bạn cần tìm phần dư của `amount` không đủ một tờ `denomination` nguyên vẹn.
- Toán tử chia lấy dư (modulo) `%` có thể giúp tìm phần dư đó.

## 6. Tính giá trị có thể đổi được

- Bạn cần tính phần trăm `spread` của `exchange_rate` bằng toán tử nhân rồi cộng vào `exchange_rate` để có tỉ giá thực tế.
- Tỉ giá thực tế cần được tính ra.
  Hãy nhớ cộng cả _tỉ giá_ và _phí đổi tiền_.
- Bạn có thể tính số tiền quy đổi chịu ảnh hưởng bởi phí hoa hồng bằng phép chia và ép kiểu sang `int`.


[division-operator]: https://docs.python.org/3/tutorial/introduction.html#numbers
[multiplication-operator]: https://docs.python.org/3/tutorial/introduction.html#numbers
[python-numbers-tutorial]: https://docs.python.org/3/tutorial/introduction.html#numbers
[python-numeric-types]: https://docs.python.org/3.9/library/stdtypes.html#numeric-types-int-float-complex
[subtraction-operator]: https://docs.python.org/3/tutorial/introduction.html#numbers
