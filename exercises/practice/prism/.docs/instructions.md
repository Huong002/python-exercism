<a id="instructions"></a>
# Hướng dẫn

Trước khi kích hoạt dàn laser, bạn phải dự đoán chính xác thứ tự các tinh thể sẽ bị tia laser chiếu trúng, được xác định bằng mã mẫu của chúng.

<a id="example-test-case"></a>
## Ca kiểm thử ví dụ

Xét cấu hình dàn tinh thể sau:

```json
{
  "start": { "x": 0, "y": 0, "angle": 0 },
  "prisms": [
    { "id": 1, "x": 10, "y": 10, "angle": -90 },
    { "id": 2, "x": 10, "y": 0, "angle": 90 },
    { "id": 3, "x": 30, "y": 10, "angle": 45 },
    { "id": 4, "x": 20, "y": 0, "angle": 0 }
  ]
}
```

<a id="whats-happening"></a>
## Điều gì đang diễn ra

Tia laser bắt đầu tại gốc toạ độ `(0, 0)` và bắn theo phương ngang sang phải ở góc 0°.
Dưới đây là đường đi từng bước của tia laser:

**Bước 1**: Tia laser đi dọc theo trục x (y = 0) và đầu tiên gặp **Tinh thể #2** tại vị trí `(10, 0)`.
Tinh thể này có góc khúc xạ 90°, nghĩa là nó bẻ tia laser vuông góc với đường đi hiện tại.
Tia laser vốn đang đi ở góc 0°, nay được chuyển hướng sang 90° (thẳng đứng hướng lên).

**Bước 2**: Tia laser nay đi thẳng đứng hướng lên từ vị trí `(10, 0)` và chiếu trúng **Tinh thể #1** tại vị trí `(10, 10)`.
Tinh thể này có góc khúc xạ -90°, bẻ tia laser một góc -90° so với hướng hiện tại của nó.
Tia laser đang đi ở góc 90°, nên sau khi khúc xạ nó trở về 0° (90° + (-90°) = 0°), lại đi theo phương ngang sang phải.

**Bước 3**: Từ vị trí `(10, 10)`, tia laser đi theo phương ngang và gặp **Tinh thể #3** tại vị trí `(30, 10)`.
Tinh thể này khúc xạ tia laser một góc 45°, đổi hướng của nó sang 45°.
Tia laser tiếp tục đi ra khoảng không ngoài dàn tinh thể.

!["Biểu đồ thể hiện đường đi của tia laser khúc xạ qua ba lăng kính."](https://assets.exercism.org/images/exercises/prism/laser_path-light.svg)
