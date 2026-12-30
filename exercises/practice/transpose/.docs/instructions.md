# Hướng dẫn

Cho một văn bản đầu vào, hãy xuất ra dạng chuyển vị của nó.

Giải thích sơ lược, phép chuyển vị của một ma trận:

```text
ABC
DEF
```

được cho bởi:

```text
AD
BE
CF
```

Hàng trở thành cột và cột trở thành hàng.
Xem [chuyển vị][transpose].

Nếu đầu vào có các hàng với độ dài khác nhau, hãy xử lý như sau:

- Đệm bên trái bằng dấu cách.
- Không đệm bên phải.

Do đó, chuyển vị ma trận này:

```text
ABC
DE
```

cho kết quả:

```text
AD
BE
C
```

Và chuyển vị:

```text
AB
DEF
```

cho kết quả:

```text
AD
BE
 F
```

Nhìn chung, tất cả các ký tự từ đầu vào cũng phải có mặt trong đầu ra đã chuyển vị.
Điều đó có nghĩa là nếu một cột trong văn bản đầu vào chỉ chứa dấu cách ở (các) hàng dưới cùng, thì hàng đầu ra tương ứng phải chứa các dấu cách ở (các) cột ngoài cùng bên phải.

[transpose]: https://en.wikipedia.org/wiki/Transpose
