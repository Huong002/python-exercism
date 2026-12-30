# Hướng dẫn

Chuyển đổi một số hệ bát phân (octal), được biểu diễn dưới dạng chuỗi (ví dụ `'1735263'`), sang giá trị thập phân tương đương từ những nguyên lý cơ bản (nghĩa là không được dùng thư viện có sẵn hoặc thư viện bên ngoài để thực hiện việc chuyển đổi).

Hãy cài đặt phép chuyển đổi từ hệ bát phân sang hệ thập phân.
Với một chuỗi đầu vào ở hệ bát phân, chương trình của bạn cần trả về kết quả ở hệ thập phân.

## Lưu ý

- Tự cài đặt thuật toán chuyển đổi.
  Không sử dụng công cụ khác để chuyển đổi thay cho bạn.
- Coi đầu vào không hợp lệ là số bát phân 0.

## Về hệ bát phân (Cơ số 8)

Hệ thập phân là hệ cơ số 10.

Một số 233 trong ký pháp cơ số 10 có thể được hiểu là tổ hợp tuyến tính của các luỹ thừa của 10:

- Chữ số ngoài cùng bên phải được nhân với 10^0 = 1
- Chữ số tiếp theo được nhân với 10^1 = 10
- ...
- Chữ số thứ *n* được nhân với 10^*(n-1)*.
- Toàn bộ các giá trị này được cộng lại với nhau.

Do đó:

```text
   233 # decimal
 = 2*10^2 + 3*10^1 + 3*10^0
 = 2*100  + 3*10   + 3*1
```

Hệ bát phân cũng tương tự, nhưng dùng luỹ thừa của 8 thay vì luỹ thừa của 10.

Do đó:

```text
   233 # octal
 = 2*8^2 + 3*8^1 + 3*8^0
 = 2*64  + 3*8   + 3*1
 = 128   + 24    + 3
 = 155
```
