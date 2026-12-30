# Hướng dẫn

Tính kết quả cho một ván cờ Hex / Polygon.

Trò chơi bàn cờ trừu tượng mang tên [Hex][hex] / Polygon / CON-TAC-TIX có luật chơi khá đơn giản, dù phức tạp trong thực tế.
Hai người chơi đặt quân cờ lên một hình bình hành gồm các ô lục giác.
Người chơi nào nối được các quân cờ của mình sang cạnh đối diện trước sẽ thắng.
Bốn cạnh của hình bình hành được chia đều cho hai người chơi (tức là một người được giao một cạnh và cạnh đối diện trực tiếp với nó, còn người kia được giao hai cạnh còn lại).

Mục tiêu của bạn là xây dựng một chương trình nhận vào biểu diễn đơn giản của bàn cờ và tính ra người thắng cuộc (hoặc chưa có ai thắng).
Lưu ý rằng không phải mọi ván chơi đều cần "công bằng".
(Ví dụ, hai người chơi có thể có số quân không bằng nhau hoặc bàn cờ có chiều rộng và chiều cao khác nhau.)

Bàn cờ trông như sau:

```text
. O . X .
 . X X O .
  O O O X .
   . X O X O
    X O O O X
```

"Người chơi `O`" đi từ trên xuống dưới, "Người chơi `X`" đi từ trái sang phải.
Trong ví dụ trên, `O` đã tạo được đường nối từ trái sang phải nhưng chưa ai thắng vì `O` không nối được cạnh trên và cạnh dưới.

[hex]: https://en.wikipedia.org/wiki/Hex_%28board_game%29
