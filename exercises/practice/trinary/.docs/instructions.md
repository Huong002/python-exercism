# Hướng dẫn

Chuyển đổi một số tam phân (trinary), được biểu diễn dưới dạng chuỗi (ví dụ '102012'), sang giá trị thập phân tương ứng dựa trên nguyên lý cơ bản.

Chương trình cần coi các chuỗi biểu diễn số tam phân không hợp lệ là giá trị 0.

Số tam phân bao gồm ba ký hiệu: 0, 1, và 2.

Vị trí cuối cùng trong một số tam phân là hàng 1.
Vị trí kế cuối là hàng 3, vị trí thứ ba từ cuối lên là hàng 9, v.v.

```shell
# "102012"
    1       0       2       0       1       2    # the number
1*3^5 + 0*3^4 + 2*3^3 + 0*3^2 + 1*3^1 + 2*3^0    # the value
  243 +     0 +    54 +     0 +     3 +     2 =  302
```

Nếu ngôn ngữ của bạn cung cấp sẵn một method trong thư viện chuẩn (*standard library*) để thực hiện phép chuyển đổi này, hãy coi như nó không tồn tại và tự mình triển khai.
