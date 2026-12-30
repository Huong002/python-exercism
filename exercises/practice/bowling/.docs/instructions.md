# Hướng dẫn

Tính điểm một ván bowling.

Bowling là trò chơi trong đó người chơi lăn một quả bóng nặng để làm đổ các chốt gỗ (pin) xếp thành hình tam giác.
Hãy viết mã để theo dõi điểm số của một ván bowling.

## Cách tính điểm Bowling

Một ván gồm 10 lượt (frame).
Mỗi frame gồm một hoặc hai lần ném bóng với 10 pin đứng sẵn lúc bắt đầu frame.
Có ba trường hợp khi tính điểm cho một frame.

- **Open frame** là frame có điểm nhỏ hơn 10.
  Trong trường hợp này, điểm của frame là số pin bị làm đổ.

- **Spare** là trường hợp cả mười pin đều bị làm đổ ở lần ném thứ hai.
  Tổng giá trị của một spare là 10 cộng với số pin bị làm đổ ở lần ném tiếp theo.

- **Strike** là trường hợp cả mười pin đều bị làm đổ ngay ở lần ném đầu tiên.
  Tổng giá trị của một strike là 10 cộng với số pin bị làm đổ ở hai lần ném tiếp theo.
  Nếu ngay sau một strike là một strike thứ hai, giá trị của strike đầu tiên chưa thể xác định cho đến khi bóng được ném thêm một lần nữa.

Dưới đây là ví dụ gồm ba frame:

|  Frame 1   |  Frame 2   |     Frame 3      |
| :--------: | :--------: | :--------------: |
| X (strike) | 5/ (spare) | 9 0 (open frame) |

Frame 1 là (10 + 5 + 5) = 20

Frame 2 là (5 + 5 + 9) = 19

Frame 3 là (9 + 0) = 9

Điều này nghĩa là tổng điểm hiện tại là 48.

Frame thứ mười trong ván là một trường hợp đặc biệt.
Nếu ai đó ném được spare hoặc strike thì họ được thêm tương ứng một hoặc hai quả bóng bù (fill ball).
Các quả fill ball dùng để tính tổng điểm của frame thứ 10.
Ném được strike hay spare ở quả fill ball không giúp người chơi có thêm fill ball nữa.
Tổng giá trị của frame thứ 10 là tổng số pin bị làm đổ.

Với frame thứ 10 là X1/ (strike rồi spare), tổng giá trị là 20.

Với frame thứ 10 là XXX (ba strike), tổng giá trị là 30.

## Yêu cầu

Viết mã để theo dõi điểm số của một ván bowling.
Mã cần hỗ trợ hai thao tác:

- `roll(pins : int)` được gọi mỗi khi người chơi ném bóng.
  Đối số (*argument*) là số pin bị làm đổ.
- `score() : int` chỉ được gọi vào thời điểm cuối cùng của ván đấu.
  Nó trả về tổng điểm của ván đấu đó.
