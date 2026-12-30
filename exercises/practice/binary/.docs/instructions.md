# Hướng dẫn

Chuyển đổi một số nhị phân được biểu diễn dưới dạng chuỗi (ví dụ `'101010'`) sang giá trị thập phân tương ứng từ các nguyên lý cơ bản.

Hãy triển khai phép chuyển đổi từ nhị phân sang thập phân.
Với một chuỗi đầu vào nhị phân, chương trình của bạn cần tạo ra đầu ra thập phân.
Chương trình cũng cần xử lý các đầu vào không hợp lệ.

## Lưu ý

- Hãy tự triển khai phép chuyển đổi.
  Không dùng công cụ hoặc hàm có sẵn khác để chuyển đổi thay bạn.

## Về hệ nhị phân (cơ số 2)

Hệ thập phân là hệ cơ số 10.

Số 23 trong hệ cơ số 10 có thể được hiểu là tổ hợp tuyến tính của các luỹ thừa cơ số 10:

- Chữ số tận cùng bên phải được nhân với 10^0 = 1
- Chữ số tiếp theo được nhân với 10^1 = 10
- ...
- Chữ số thứ *n* được nhân với 10^*(n-1)*.
- Toàn bộ các giá trị này được cộng lại với nhau.

Do đó: `23 => 2*10^1 + 3*10^0 => 2*10 + 3*1 = 23 base 10`

Hệ nhị phân tương tự, nhưng dùng các luỹ thừa của 2 thay vì luỹ thừa của 10.

Do đó: `101 => 1*2^2 + 0*2^1 + 1*2^0 => 1*4 + 0*2 + 1*1 => 4 + 1 => 5 base 10`.
