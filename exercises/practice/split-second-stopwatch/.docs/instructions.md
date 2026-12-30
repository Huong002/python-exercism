# Hướng dẫn

Nhiệm vụ của bạn là xây dựng một đồng hồ bấm giờ để theo dõi chính xác thời gian từng vòng chạy.

Đồng hồ bấm giờ sử dụng bốn lệnh (bắt đầu, dừng, ghi vòng và đặt lại) để theo dõi:

1. Thời gian đang tính của vòng hiện tại
2. Thời gian các vòng đã ghi nhận trước đó

Những lệnh nào có thể sử dụng phụ thuộc vào trạng thái hiện tại của đồng hồ bấm giờ:

1. Sẵn sàng (Ready): trạng thái ban đầu
2. Đang chạy (Running): đang theo dõi thời gian
3. Đã dừng (Stopped): không theo dõi thời gian

| Lệnh  | Trạng thái đầu | Trạng thái cuối | Tác dụng                                                          |
| ----- | -------------- | --------------- | ----------------------------------------------------------------- |
| Start | Ready          | Running         | Bắt đầu theo dõi thời gian                                        |
| Start | Stopped        | Running         | Tiếp tục theo dõi thời gian                                       |
| Stop  | Running        | Stopped         | Dừng theo dõi thời gian                                           |
| Lap   | Running        | Running         | Thêm vòng hiện tại vào danh sách vòng trước đó, rồi đặt lại vòng hiện tại |
| Reset | Stopped        | Ready           | Đặt lại vòng hiện tại và xoá toàn bộ các vòng trước đó            |
