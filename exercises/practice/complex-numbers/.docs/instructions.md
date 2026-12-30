# Hướng dẫn

Một **số phức** được biểu diễn dưới dạng `z = a + b * i`, trong đó:

- `a` là **phần thực** (một số thực),

- `b` là **phần ảo** (cũng là một số thực), và

- `i` là **đơn vị ảo** thoả mãn `i^2 = -1`.

## Các phép toán trên số phức

### Số phức liên hợp

Số phức liên hợp của số phức `z = a + b * i` được cho bởi:

```text
zc = a - b * i
```

### Giá trị tuyệt đối

Giá trị tuyệt đối (hoặc mô-đun) của `z` được định nghĩa là:

```text
|z| = sqrt(a^2 + b^2)
```

Bình phương của giá trị tuyệt đối được tính bằng tích của `z` và số phức liên hợp `zc` của nó:

```text
|z|^2 = z * zc = a^2 + b^2
```

### Phép cộng

Tổng của hai số phức `z1 = a + b * i` và `z2 = c + d * i` được tính bằng cách cộng riêng phần thực và phần ảo của chúng:

```text
z1 + z2 = (a + b * i) + (c + d * i)
        = (a + c) + (b + d) * i
```

### Phép trừ

Hiệu của hai số phức thu được bằng cách trừ lần lượt các phần tương ứng của chúng:

```text
z1 - z2 = (a + b * i) - (c + d * i)
        = (a - c) + (b - d) * i
```

### Phép nhân

Tích của hai số phức được định nghĩa là:

```text
z1 * z2 = (a + b * i) * (c + d * i)
        = (a * c - b * d) + (b * c + a * d) * i
```

### Nghịch đảo

Nghịch đảo của một số phức khác 0 được cho bởi:

```text
1 / z = 1 / (a + b * i)
      = a / (a^2 + b^2) - b / (a^2 + b^2) * i
```

### Phép chia

Phép chia một số phức cho một số phức khác được cho bởi:

```text
z1 / z2 = z1 * (1 / z2)
        = (a + b * i) / (c + d * i)
        = (a * c + b * d) / (c^2 + d^2) + (b * c - a * d) / (c^2 + d^2) * i
```

### Luỹ thừa

Luỹ thừa của _e_ (cơ số của logarit tự nhiên) với số mũ phức có thể được biểu diễn bằng công thức Euler:

```text
e^(a + b * i) = e^a * e^(b * i)
              = e^a * (cos(b) + i * sin(b))
```

## Yêu cầu triển khai

Do bạn không được dùng hỗ trợ tích hợp sẵn cho số phức, hãy triển khai các phép toán sau:

- **phép cộng** hai số phức
- **phép trừ** hai số phức
- **phép nhân** hai số phức
- **phép chia** hai số phức
- **số phức liên hợp** của một số phức
- **giá trị tuyệt đối** của một số phức
- **luỹ thừa** của _e_ (cơ số của logarit tự nhiên) với một số phức
