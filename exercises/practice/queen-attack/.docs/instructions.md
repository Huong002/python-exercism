# Hướng dẫn

Cho biết vị trí của hai quân hậu trên bàn cờ vua, hãy xác định xem chúng có ở vị trí có thể tấn công lẫn nhau hay không.

Trong trò chơi cờ vua, một quân hậu có thể tấn công các quân cờ nằm trên cùng hàng, cùng cột hoặc cùng đường chéo.

Một bàn cờ vua có thể được biểu diễn bằng một mảng 8 x 8.

Vì vậy, nếu bạn được cho biết quân hậu trắng ở `c5` (đánh số từ 0 ở cột 2, hàng 3) và quân hậu đen ở `f2` (đánh số từ 0 ở cột 5, hàng 6), thì bạn biết rằng bàn cờ được bố trí như sau:

![Một bàn cờ vua với hai quân hậu. Các mũi tên xuất phát từ quân hậu tại c5 chỉ ra các hướng có thể bắt quân dọc theo cột, hàng và đường chéo.](https://assets.exercism.org/images/exercises/queen-attack/queen-capture.svg)

Bạn cũng có thể trả lời xem hai quân hậu có thể tấn công lẫn nhau hay không.
Trong trường hợp này, câu trả lời sẽ là có, chúng có thể, vì cả hai quân cờ đều nằm trên cùng một đường chéo.

## Ghi công

Hình ảnh bàn cờ vua được tạo bởi [habere-et-dispertire][habere-et-dispertire] bằng LaTeX và [gói chessboard][chessboard-package] của Ulrike Fischer.

[habere-et-dispertire]: https://exercism.org/profiles/habere-et-dispertire
[chessboard-package]: https://github.com/u-fischer/chessboard
