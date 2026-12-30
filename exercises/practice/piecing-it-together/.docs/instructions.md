# Hướng dẫn

Cho một phần thông tin về một trò chơi ghép hình, hãy bổ sung các phần còn thiếu.

Nếu thông tin không đủ để hoàn thiện các chi tiết, hoặc nếu các phần đã cho mâu thuẫn với nhau, bạn cần thông báo cho người dùng.

Thông tin đầy đủ về trò chơi ghép hình bao gồm các phần sau:

- `pieces`: Tổng số mảnh ghép
- `border`: Số mảnh ghép ở viền
- `inside`: Số mảnh ghép bên trong (không nằm ở viền)
- `rows`: Số hàng
- `columns`: Số cột
- `aspect_ratio`: Tỉ lệ khung hình giữa số cột và số hàng
- `format`: Định dạng của trò chơi ghép hình, có thể là `portrait`, `square`, hoặc `landscape`

Trong bài tập này, bạn có thể giả định các mảnh ghép hình vuông, nhờ đó có thể suy ra định dạng từ tỉ lệ khung hình:

- Nếu tỉ lệ khung hình nhỏ hơn 1, định dạng là `portrait`
- Nếu tỉ lệ khung hình bằng 1, định dạng là `square`
- Nếu tỉ lệ khung hình lớn hơn 1, định dạng là `landscape`

## Ba ví dụ

### Dọc (Portrait)

Một trò chơi ghép hình dọc với 6 mảnh ghép, tất cả đều là mảnh ghép ở viền và không có mảnh ghép bên trong.
Nó có 2 cột và 3 hàng.
Tỉ lệ khung hình là 0.666666... (2/3).

![Một trò chơi ghép hình 2 x 3](https://assets.exercism.org/images/exercises/piecing-it-together/jigsaw-puzzle-2x3.svg)

### Vuông (Square)

Một trò chơi ghép hình vuông với 9 mảnh ghép, tất cả đều là mảnh ghép ở viền ngoại trừ mảnh ở chính giữa là mảnh ghép bên trong.
Nó có 3 cột và 3 hàng.
Tỉ lệ khung hình là 1.0 (3/3).

![Một trò chơi ghép hình 3 x 3](https://assets.exercism.org/images/exercises/piecing-it-together/jigsaw-puzzle-3x3.svg)

### Ngang (Landscape)

Một trò chơi ghép hình ngang với 12 mảnh ghép, trong đó có 10 mảnh ghép ở viền và 2 mảnh ghép bên trong.
Nó có 4 cột và 3 hàng.
Tỉ lệ khung hình là 1.333333... (4/3).

![Một trò chơi ghép hình 4 x 3](https://assets.exercism.org/images/exercises/piecing-it-together/jigsaw-puzzle-4x3.svg)
