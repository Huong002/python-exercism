# Hướng dẫn

Trong bài tập này, bạn sẽ viết một chương trình xác định trạng thái của một ván [tic-tac-toe][tic-tac-toe].
(_Bạn cũng có thể biết đến trò chơi này với tên "noughts and crosses" hoặc "Xs and Os"._)

Trò chơi được chơi trên một lưới 3×3.
Người chơi lần lượt đặt các quân `X` và `O` lên lưới.
Ván chơi kết thúc khi một người chơi thắng bằng cách đặt ba quân của mình thẳng hàng theo hàng ngang, cột dọc hoặc đường chéo trên lưới, hoặc khi toàn bộ lưới đã được điền kín.

Trong bài tập này, chúng ta sẽ giả định rằng `X` đi trước.

Nhiệm vụ của bạn là xác định trạng thái của một ván chơi cho trước.

Có 3 trạng thái ván chơi có thể xảy ra:

- Ván chơi **đang diễn ra**.
- Ván chơi kết thúc **hoà**.
- Ván chơi kết thúc với **chiến thắng**.

Nếu bàn cờ cho trước không hợp lệ, hãy ném ra một lỗi phù hợp.

Nếu bàn cờ thoả mãn các điều kiện sau, nó là không hợp lệ:

- Bàn cờ không thể đạt được khi đi theo đúng thứ tự lượt (nhớ rằng `X` đi trước).
- Ván chơi vẫn tiếp tục sau khi đã kết thúc.

## Ví dụ

### Ván chơi đang diễn ra

```text
   |   |
 X |   |
___|___|___
   |   |
   | X | O
___|___|___
   |   |
 O | X |
   |   |
```

### Hoà

```text
   |   |
 X | O | X
___|___|___
   |   |
 X | X | O
___|___|___
   |   |
 O | X | O
   |   |
```

### Chiến thắng

```text
   |   |
 X | X | X
___|___|___
   |   |
   | O | O
___|___|___
   |   |
   |   |
   |   |
```

### Không hợp lệ

#### Sai thứ tự lượt

```text
   |   |
 O | O | X
___|___|___
   |   |
   |   |
___|___|___
   |   |
   |   |
   |   |
```

#### Tiếp tục chơi sau khi đã thắng

```text
   |   |
 X | X | X
___|___|___
   |   |
 O | O | O
___|___|___
   |   |
   |   |
   |   |
```

[tic-tac-toe]: https://en.wikipedia.org/wiki/Tic-tac-toe
