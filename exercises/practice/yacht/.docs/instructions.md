# Hướng dẫn

Cho trước năm viên xúc xắc và một hạng mục, hãy tính điểm của các viên xúc xắc đó cho hạng mục tương ứng.

~~~~exercism/note
Bạn sẽ luôn được cung cấp năm viên xúc xắc.
Giá trị của mỗi viên xúc xắc sẽ nằm trong khoảng từ một đến sáu (bao gồm cả hai đầu mút).
Các viên xúc xắc có thể không theo thứ tự.
~~~~

## Cách tính điểm trong Yacht

| Hạng mục        | Điểm                       | Mô tả                                       | Ví dụ                  |
| --------------- | -------------------------- | ------------------------------------------- | ---------------------- |
| Ones            | 1 × số lượng mặt 1         | Tổ hợp bất kỳ                               | 1 1 1 4 5 được 3 điểm  |
| Twos            | 2 × số lượng mặt 2         | Tổ hợp bất kỳ                               | 2 2 3 4 5 được 4 điểm  |
| Threes          | 3 × số lượng mặt 3         | Tổ hợp bất kỳ                               | 3 3 3 3 3 được 15 điểm |
| Fours           | 4 × số lượng mặt 4         | Tổ hợp bất kỳ                               | 1 2 3 3 5 được 0 điểm  |
| Fives           | 5 × số lượng mặt 5         | Tổ hợp bất kỳ                               | 5 1 5 2 5 được 15 điểm |
| Sixes           | 6 × số lượng mặt 6         | Tổ hợp bất kỳ                               | 2 3 4 5 6 được 6 điểm  |
| Full House      | Tổng của các viên xúc xắc  | Ba viên cùng một số và hai viên cùng số khác | 3 3 3 5 5 được 19 điểm |
| Four of a Kind  | Tổng của bốn viên xúc xắc  | Ít nhất bốn viên có cùng mặt                | 4 4 4 4 6 được 16 điểm |
| Little Straight | 30 điểm                    | 1-2-3-4-5                                   | 1 2 3 4 5 được 30 điểm |
| Big Straight    | 30 điểm                    | 2-3-4-5-6                                   | 2 3 4 5 6 được 30 điểm |
| Choice          | Tổng của các viên xúc xắc  | Tổ hợp bất kỳ                               | 2 3 3 4 6 được 18 điểm |
| Yacht           | 50 điểm                    | Cả năm viên đều có cùng mặt                 | 4 4 4 4 4 được 50 điểm |

Nếu các viên xúc xắc **không** thoả mãn yêu cầu của hạng mục, điểm sẽ bằng không.
Ví dụ, nếu _Four Of A Kind_ được tính vào hạng mục _Yacht_, bạn sẽ được không điểm.
Một bộ _Yacht_ được tính không điểm nếu đưa vào hạng mục _Full House_.
