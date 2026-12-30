# Hướng dẫn

Trong bài tập này, bạn sẽ mô phỏng một trò chơi rất giống trò chơi bài cổ điển **Camicia**.
Chương trình của bạn sẽ nhận cấu hình ban đầu của bộ bài của hai người chơi và phải mô phỏng trò chơi cho đến khi kết thúc (hoặc phát hiện nó sẽ không bao giờ kết thúc).

## Luật chơi

- Bộ bài được chia cho **hai người chơi**.
  Các lá bài của mỗi người được đọc từ trái sang phải, trong đó lá ngoài cùng bên trái là lá trên cùng của bộ bài.
- Một vòng gồm cả hai người chơi đánh ra ít nhất một lá bài.
- Người chơi lần lượt đặt **lá bài trên cùng** trong bộ bài của mình vào chồng bài ở giữa.
- Nếu lá bài là **lá số** (2-10), lượt chơi chỉ đơn giản chuyển sang người còn lại.
- Nếu lá bài là **lá phạt** (payment card), người kia phải nộp phạt:
  - **J** → đối thủ phải nộp 1 lá
  - **Q** → đối thủ phải nộp 2 lá
  - **K** → đối thủ phải nộp 3 lá
  - **A** → đối thủ phải nộp 4 lá
- Nếu người đang nộp phạt lật ra một lá phạt khác, họ ngừng nộp phạt.
  Người kia sau đó phải nộp phạt theo lá phạt mới này.
- Nếu tiền phạt được nộp đủ mà không bị gián đoạn, người đã đặt **lá phạt cuối cùng** sẽ thu hồi chồng bài ở giữa và đặt xuống đáy bộ bài của mình.
  Người đó sẽ bắt đầu vòng tiếp theo.
- Nếu một người chơi hết bài và không thể đánh tiếp (khi đang nộp phạt hoặc khi đến lượt), người chơi còn lại sẽ thu hồi chồng bài ở giữa.
- Thời điểm một người chơi thu hồi bài từ chồng ở giữa được gọi là một **trick**.
- Nếu một người chơi nắm giữ toàn bộ các lá bài sau một trick, trò chơi **kết thúc**.
- Trò chơi **rơi vào vòng lặp** ngay khi các bộ bài giống hệt trạng thái trước đó trong ván, **không** tính giá trị các lá số!

## Ví dụ

Một ví dụ nhỏ về ván đấu kết thúc.

| Round | Player A     | Player B                   | Pile                       | Penalty Due |
| :---- | :----------- | :------------------------- | :------------------------- | :---------- |
| 1     | 2 A 7 8 Q 10 | 3 4 5 6 K 9 J              |                            | -           |
| 1     | A 7 8 Q 10   | 3 4 5 6 K 9 J              | 2                          | -           |
| 1     | A 7 8 Q 10   | 4 5 6 K 9 J                | 2 3                        | -           |
| 1     | 7 8 Q 10     | 4 5 6 K 9 J                | 2 3 A                      | Player B: 4 |
| 1     | 7 8 Q 10     | 5 6 K 9 J                  | 2 3 A 4                    | Player B: 3 |
| 1     | 7 8 Q 10     | 6 K 9 J                    | 2 3 A 4 5                  | Player B: 2 |
| 1     | 7 8 Q 10     | K 9 J                      | 2 3 A 4 5 6                | Player B: 1 |
| 1     | 7 8 Q 10     | 9 J                        | 2 3 A 4 5 6 K              | Player A: 3 |
| 1     | 8 Q 10       | 9 J                        | 2 3 A 4 5 6 K 7            | Player A: 2 |
| 1     | Q 10         | 9 J                        | 2 3 A 4 5 6 K 7 8          | Player A: 1 |
| 1     | 10           | 9 J                        | 2 3 A 4 5 6 K 7 8 Q        | Player B: 2 |
| 1     | 10           | J                          | 2 3 A 4 5 6 K 7 8 Q 9      | Player B: 1 |
| 1     | 10           | -                          | 2 3 A 4 5 6 K 7 8 Q 9 J    | Player A: 1 |
| 1     | -            | -                          | 2 3 A 4 5 6 K 7 8 Q 9 J 10 | -           |
| 2     | -            | 2 3 A 4 5 6 K 7 8 Q 9 J 10 | -                          | -           |

status: `"finished"`, cards: 13, tricks: 1

Đây là một ví dụ nhỏ về ván đấu rơi vào vòng lặp.

| Round | Player A | Player B | Pile  | Penalty Due |
| :---- | :------- | :------- | :---- | :---------- |
| 1     | J 2 3    | 4 J 5    | -     | -           |
| 1     | 2 3      | 4 J 5    | J     | Player B: 1 |
| 1     | 2 3      | J 5      | J 4   | -           |
| 2     | 2 3 J 4  | J 5      | -     | -           |
| 2     | 3 J 4    | J 5      | 2     | -           |
| 2     | 3 J 4    | 5        | 2 J   | Player A: 1 |
| 2     | J 4      | 5        | 2 J 3 | -           |
| 3     | J 4      | 5 2 J 3  | -     | -           |
| 3     | J 4      | 2 J 3    | 5     | -           |
| 3     | 4        | 2 J 3    | 5 J   | Player B: 1 |
| 3     | 4        | J 3      | 5 J 2 | -           |
| 4     | 4 5 J 2  | J 3      | -     | -           |

Bắt đầu vòng 4 trùng với bắt đầu vòng 2.
Hãy nhớ rằng, giá trị của các lá số không quan trọng.

status: `"loop"`, cards: 8, tricks: 3

## Nhiệm vụ của bạn

- Dựa trên đầu vào, mô phỏng trò chơi theo các luật trên.
- Xác định các thông tin sau về ván đấu:
  - **Status**: `"finished"` hoặc `"loop"`
  - **Cards**: tổng số lá bài đã được đánh ra trong suốt ván đấu
  - **Tricks**: số lần chồng bài ở giữa được thu hồi

~~~~exercism/advanced
Với những ai muốn thử sức với một thử thách thú vị hơn, cuộc săn tìm các kỷ lục khác cho ván đấu kết thúc dài nhất vẫn đang mở.
Có tới 653.534.134.886.878.245.000 (xấp xỉ 654 nghìn tỷ tỷ) khả năng, và chúng ta vẫn chưa tính hết được tất cả!
~~~~
