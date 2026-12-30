<a id="instructions"></a>
# Hướng dẫn

Đổi gốc một cây sang một nút được chọn.

Một [cây][wiki-tree] là một loại [đồ thị][wiki-graph] đặc biệt, trong đó mọi nút đều liên thông với nhau nhưng không có chu trình.
Điều đó có nghĩa là luôn có đúng một đường đi từ nút này sang nút khác với mọi cặp nút.

Bài tập này xoay quanh việc đổi hướng một cây để nhìn mọi thứ từ một góc độ khác.
Ví dụ, cây gia phả thường được trình bày từ góc nhìn của tổ tiên:

```text
    +------0------+
    |      |      |
  +-1-+  +-2-+  +-3-+
  |   |  |   |  |   |
  4   5  6   7  8   9
```

Tuy nhiên, một cây không có hướng cố định sẵn.
Cùng thông tin đó có thể được trình bày từ góc nhìn của bất kỳ nút nào khác trong cây, bằng cách kéo nút đó lên làm gốc và kéo theo toàn bộ các mối quan hệ của nó.
Vì vậy, cùng cây đó nhìn từ góc độ của nút 6 sẽ trông như sau:

```text
        6
        |
  +-----2-----+
  |           |
  7     +-----0-----+
        |           |
      +-1-+       +-3-+
      |   |       |   |
      4   5       8   9
```

Điều này giúp chúng ta mô tả đường đi giữa hai nút đơn giản hơn.
Ví dụ, đường đi từ 6-9 (trong cây đầu tiên phải đi ngược lên gốc rồi đi xuống một nút lá khác) có thể thấy rõ là đi theo đường 6-2-0-3-9.

Bài tập này yêu cầu bạn nhận một cây đầu vào và đổi hướng cây đó từ góc nhìn của một trong các nút.

[wiki-graph]: https://en.wikipedia.org/wiki/Graph_(discrete_mathematics)
[wiki-tree]: https://en.wikipedia.org/wiki/Tree_(graph_theory)
