# Hướng dẫn

## Gam nửa cung (Chromatic Scales)

Các gam trong âm nhạc phương Tây dựa trên gam nửa cung (chromatic, 12 nốt).
Gam này có thể được biểu diễn bằng nhóm cao độ sau:

> A, A♯, B, C, C♯, D, D♯, E, F, F♯, G, G♯

Một nốt thăng (được ký hiệu bằng ♯) cũng có thể được biểu diễn thành nốt giáng của nốt ngay phía trên nó (được ký hiệu bằng ♭), vì vậy gam nửa cung cũng có thể được viết như sau:

> A, B♭, B, C, D♭, D, E♭, E, F, G♭, G, A♭

Gam trưởng, gam thứ và các điệu thức là những tập con của tập hợp mười hai cao độ này.
Chúng có bảy cao độ và được gọi là gam tự nhiên (diatonic).
Tập hợp các nốt trong các gam này được viết bằng dấu thăng hoặc dấu giáng, tuỳ thuộc vào âm chủ (nốt bắt đầu).
Dưới đây là bảng cho biết liệu cách biểu diễn bằng dấu giáng hay dấu thăng sẽ được dùng cho một âm chủ nhất định:

| Hoá biểu | Trưởng                | Thứ                  |
| -------- | --------------------- | -------------------- |
| Tự nhiên | C                     | a                    |
| Thăng    | G, D, A, E, B, F♯     | e, b, f♯, c♯, g♯, d♯ |
| Giáng    | F, B♭, E♭, A♭, D♭, G♭ | d, g, c, f, b♭, e♭   |

Lưu ý rằng theo quy ước nhạc lý phổ biến, các nốt tự nhiên "C" và "a" đi theo gam thăng khi đi lên và gam giáng khi đi xuống.
Trong phạm vi bài tập này, gam chỉ đi lên.

### Nhiệm vụ

Cho trước một âm chủ, hãy tạo ra gam nửa cung gồm 12 nốt bắt đầu từ âm chủ đó.

- Dịch chuyển gam cơ sở phù hợp sao cho cả 12 nốt được trả về bắt đầu từ âm chủ đã cho.
- Với âm chủ đã cho, hãy xác định xem gam sẽ được trả về bằng dấu giáng hay dấu thăng.
- Trả về tất cả các nốt bằng chữ in hoa (ngoại trừ `b` cho dấu giáng) bất kể cách viết hoa hay thường của âm chủ đã cho.

## Gam tự nhiên (Diatonic Scales)

Gam tự nhiên và tất cả các gam khác bắt nguồn từ gam nửa cung đều được xây dựng dựa trên các quãng.
Một quãng là khoảng cách giữa hai cao độ.

Quãng đơn giản nhất nằm giữa hai nốt liền kề và được gọi là "nửa cung" (half step) hoặc "quãng hai thứ" (minor second, đôi khi viết là chữ "m" thường).
Quãng giữa hai nốt có một nốt ở giữa được gọi là "một cung" (whole step) hoặc "quãng hai trưởng" (major second, viết là chữ "M" hoa).
Các gam tự nhiên chỉ được xây dựng bằng hai quãng này giữa các nốt liền kề.

Các gam không tự nhiên có thể chứa các quãng khác.
Quãng "hai tăng" (augmented second), viết là "A", có hai nốt ở giữa (ví dụ: từ A đến C hoặc D♭ đến E) hoặc bằng "một cung" cộng "nửa cung".
Cũng có những quãng nhỏ hơn và lớn hơn, nhưng chúng sẽ không xuất hiện trong bài tập này.

### Nhiệm vụ

Cho trước một âm chủ và một tập hợp các quãng, hãy tạo ra gam nhạc bắt đầu từ âm chủ và tuân theo mẫu quãng được chỉ định.

Điều này tương tự như việc tạo gam nửa cung, ngoại trừ việc thay vì trả về 12 nốt, bạn sẽ trả về N+1 nốt cho N quãng.
Nốt đầu tiên luôn là âm chủ đã cho.
Sau đó, với mỗi quãng trong mẫu, nốt tiếp theo được xác định bằng cách bắt đầu từ nốt trước đó và bỏ qua số nốt tương ứng với quãng.

Ví dụ, bắt đầu với G và sử dụng bảy quãng MMmMMMm, chúng ta sẽ có tám nốt sau:

| Nốt  | Lý do                                                     |
| ---- | --------------------------------------------------------- |
| G    | Âm chủ                                                    |
| A    | M biểu thị một cung từ G, bỏ qua G♯                       |
| B    | M biểu thị một cung từ A, bỏ qua A♯                       |
| C    | m biểu thị nửa cung từ B, không bỏ qua nốt nào            |
| D    | M biểu thị một cung từ C, bỏ qua C♯                       |
| E    | M biểu thị một cung từ D, bỏ qua D♯                       |
| F♯   | M biểu thị một cung từ E, bỏ qua F                        |
| G    | m biểu thị nửa cung từ F♯, không bỏ qua nốt nào           |
