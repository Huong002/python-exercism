# Hướng dẫn

Nhiệm vụ của bạn là xuất ra N hàng đầu tiên của tam giác Pascal.

[Tam giác Pascal][wikipedia] là một mảng hình tam giác gồm các số nguyên dương.

Trong tam giác Pascal, số lượng giá trị ở mỗi hàng bằng với số thứ tự của hàng đó (bắt đầu từ một).
Do đó, hàng đầu tiên có một giá trị, hàng thứ hai có hai giá trị, và cứ tiếp tục như vậy.

Hàng đầu tiên (trên cùng) có một giá trị duy nhất: `1`.
Giá trị của các hàng tiếp theo được tính bằng cách cộng các số nằm ngay bên phải và bên trái vị trí hiện tại ở hàng liền trước.

Nếu hàng liền trước _không_ có giá trị ở bên trái hoặc bên phải vị trí hiện tại (điều này chỉ xảy ra ở các vị trí ngoài cùng bên trái và ngoài cùng bên phải), hãy coi giá trị tại vị trí đó là không (thực chất là "bỏ qua" nó trong phép cộng).

## Ví dụ

Hãy xem 5 hàng đầu tiên của tam giác Pascal:

```text
    1
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1
```

Hàng trên cùng có một giá trị là `1`.

Các giá trị ngoài cùng bên trái và ngoài cùng bên phải chỉ có một vị trí liền trước cần xét, lần lượt là vị trí bên phải và vị trí bên trái của nó.
Vì giá trị trên cùng là `1`, suy ra tất cả các giá trị ngoài cùng bên trái và ngoài cùng bên phải cũng đều là `1`.

Tất cả các giá trị còn lại đều có hai vị trí cần xét.
Ví dụ, giá trị ở giữa của hàng thứ năm (`1 4 6 4 1`) là `6`, vì hai giá trị bên trái và bên phải của nó ở hàng liền trước là `3` và `3`.

[wikipedia]: https://en.wikipedia.org/wiki/Pascal%27s_triangle