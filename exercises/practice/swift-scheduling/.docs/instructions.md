# Hướng dẫn

Nhiệm vụ của bạn là chuyển đổi các mô tả ngày giao hàng thành ngày giao hàng _thực tế_, dựa trên thời điểm cuộc họp bắt đầu.

Có hai loại mô tả ngày giao hàng:

1. Cố định: một tập hợp các từ được định sẵn.
2. Biến thiên: các từ có thành phần thay đổi, nhưng tuân theo một tập hợp các mẫu định sẵn.

## Mô tả ngày giao hàng cố định

Có ba mô tả ngày giao hàng cố định:

- `"NOW"`
- `"ASAP"` (Càng sớm càng tốt)
- `"EOW"` (Cuối tuần)

Bảng sau đây cho thấy cách diễn giải chúng:

| Mô tả    | Thời điểm bắt đầu cuộc họp | Ngày giao hàng                   |
| -------- | -------------------------- | -------------------------------- |
| `"NOW"`  | -                          | Hai giờ sau khi cuộc họp bắt đầu |
| `"ASAP"` | Trước 13:00                | Hôm nay lúc 17:00                |
| `"ASAP"` | Sau hoặc vào lúc 13:00     | Ngày mai lúc 13:00               |
| `"EOW"`  | Thứ Hai, Thứ Ba, hoặc Thứ Tư | Thứ Sáu lúc 17:00              |
| `"EOW"`  | Thứ Năm hoặc Thứ Sáu       | Chủ Nhật lúc 20:00               |

## Mô tả ngày giao hàng biến thiên

Có hai mẫu mô tả ngày giao hàng biến thiên:

- `"<N>M"` (Tháng thứ N)
- `"Q<N>"` (Quý thứ N)

| Mô tả    | Thời điểm bắt đầu cuộc họp | Ngày giao hàng                                                |
| -------- | -------------------------- | ------------------------------------------------------------- |
| `"<N>M"` | Trước tháng thứ N          | Lúc 8:00 vào ngày làm việc _đầu tiên_ của tháng thứ N năm nay |
| `"<N>M"` | Sau hoặc trong tháng thứ N | Lúc 8:00 vào ngày làm việc _đầu tiên_ của tháng thứ N năm sau |
| `"Q<N>"` | Trước hoặc trong quý thứ N | Lúc 8:00 vào ngày làm việc _cuối cùng_ của quý thứ N năm nay  |
| `"Q<N>"` | Sau quý thứ N              | Lúc 8:00 vào ngày làm việc _cuối cùng_ của quý thứ N năm sau  |

~~~~exercism/note
Một ngày làm việc là Thứ Hai, Thứ Ba, Thứ Tư, Thứ Năm, hoặc Thứ Sáu.

Một năm có bốn quý, mỗi quý có ba tháng:
1. Tháng 1/Tháng 2/Tháng 3
2. Tháng 4/Tháng 5/Tháng 6
3. Tháng 7/Tháng 8/Tháng 9
4. Tháng 10/Tháng 11/Tháng 12.
~~~~
