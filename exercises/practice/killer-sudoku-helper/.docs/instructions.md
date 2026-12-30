# Hướng dẫn

Một người bạn của bạn đang học cách giải Killer Sudoku (luật chơi ở bên dưới) nhưng gặp khó khăn khi xác định những chữ số nào có thể điền vào một lồng (*cage*).
Họ nhờ bạn giúp bằng cách viết một chương trình nhỏ liệt kê tất cả các tổ hợp hợp lệ cho một lồng cho trước, cùng với mọi ràng buộc ảnh hưởng đến lồng đó.

Để kết quả đầu ra của chương trình dễ đọc, các tổ hợp trả về phải được sắp xếp.

## Luật chơi Killer Sudoku

- Áp dụng [luật Sudoku chuẩn][sudoku-rules].
- Các chữ số trong một lồng (thường được đánh dấu bằng đường nét đứt) có tổng bằng con số nhỏ ghi ở góc lồng.
- Mỗi chữ số chỉ được xuất hiện một lần trong một lồng.

Để xem giải thích chi tiết hơn, bạn có thể tham khảo [hướng dẫn này][killer-guide].

## Ví dụ 1: Lồng chỉ có 1 tổ hợp khả thi

Trong một lồng 3 chữ số có tổng bằng 7, chỉ có một tổ hợp hợp lệ: 124.

- 1 + 2 + 4 = 7
- Bất kỳ tổ hợp nào khác có tổng bằng 7, ví dụ 232, đều vi phạm luật không lặp lại chữ số trong cùng một lồng.

![Lưới Sudoku với ba lồng killer được đánh dấu nhóm lại với nhau.
Lồng killer thứ nhất nằm trong ô 3×3 ở góc trên bên trái của lưới.
Cột giữa của ô đó tạo thành lồng, gồm các ô từ trên xuống dưới: ô đầu chứa số 1 và dấu ghi chú số 7 biểu thị tổng lồng là 7, ô thứ hai chứa số 2, ô thứ ba chứa số 5.
Các số này được tô đỏ để báo lỗi.
Lồng killer thứ hai nằm trong ô 3×3 ở giữa lưới.
Cột giữa của ô đó tạo thành lồng, gồm các ô từ trên xuống dưới: ô đầu chứa số 1 và dấu ghi chú số 7 biểu thị tổng lồng là 7, ô thứ hai chứa số 2, ô thứ ba chứa số 4.
Không có số nào trong lồng này bị tô đỏ nên không có lỗi.
Lồng killer thứ ba đi theo góc ngoài của ô 3×3 ở giữa lưới.
Nó gồm ba ô sau: ô trên cùng bên trái của lồng chứa số 2 (tô đỏ) và tổng lồng là 7.
Ô trên cùng bên phải của lồng chứa số 3.
Ô dưới cùng bên phải của lồng chứa số 2 (tô đỏ).
Tất cả các ô khác đều trống.][one-solution-img]

## Ví dụ 2: Lồng có nhiều tổ hợp

Trong một lồng 2 chữ số có tổng bằng 10, có 4 tổ hợp khả thi:

- 19
- 28
- 37
- 46

![Lưới Sudoku với tất cả các ô đều trống ngoại trừ cột giữa (cột 5) có 8 hàng được điền.
Mỗi hai hàng liên tiếp tạo thành một lồng killer và được đánh dấu nhóm lại với nhau.
Từ trên xuống dưới: nhóm thứ nhất là ô có giá trị 1 và dấu ghi chú tổng lồng là 10, ô có giá trị 9.
Nhóm thứ hai là ô có giá trị 2 và dấu ghi chú 10, ô có giá trị 8.
Nhóm thứ ba là ô có giá trị 3 và dấu ghi chú 10, ô có giá trị 7.
Nhóm thứ tư là ô có giá trị 4 và dấu ghi chú 10, ô có giá trị 6.
Ô cuối cùng trong cột trống.][four-solutions-img]

## Ví dụ 3: Lồng có nhiều tổ hợp nhưng bị ràng buộc

Trong một lồng 2 chữ số có tổng bằng 10, khi cột đó đã chứa số 1 và số 4, có 2 tổ hợp khả thi:

- 28
- 37

19 và 46 không khả thi do trong cột đã có 1 và 4 theo luật Sudoku chuẩn.

![Lưới Sudoku với tất cả các ô đều trống ngoại trừ cột giữa (cột 5) có 8 hàng được điền.
Hàng đầu chứa số 4, hàng thứ hai trống, và hàng thứ ba chứa số 1.
Số 1 được tô đỏ để báo lỗi.
6 hàng cuối cùng trong cột tạo thành các lồng killer gồm hai ô mỗi lồng.
Từ trên xuống dưới: nhóm thứ nhất là ô có giá trị 2 và dấu ghi chú tổng lồng là 10, ô có giá trị 8.
Nhóm thứ hai là ô có giá trị 3 và dấu ghi chú 10, ô có giá trị 7.
Nhóm thứ ba là ô có giá trị 1 (tô đỏ) và dấu ghi chú 10, ô có giá trị 9.][not-possible-img]

## Tự thử sức

Nếu bạn muốn thử sức với một bài Killer Sudoku dễ tiếp cận, bạn có thể thử [câu đố này][clover-puzzle] của Clover, được [Mark Goodliffe giới thiệu trên Cracking The Cryptic ngày 21 tháng 6 năm 2021][goodliffe-video].

Bạn cũng có thể tìm thấy Killer Sudoku với nhiều mức độ khó khác nhau trên nhiều tờ báo, ứng dụng Sudoku, sách và trang web.

## Nguồn ảnh

Các ảnh chụp màn hình ở trên được tạo bằng F-Puzzles.com, một công cụ thiết kế câu đố của Eric Fox.

[sudoku-rules]: https://en.wikipedia.org/wiki/Sudoku
[killer-guide]: https://en.wikipedia.org/wiki/Killer_sudoku
[one-solution-img]: https://assets.exercism.org/images/exercises/killer-sudoku-helper/example1.png
[four-solutions-img]: https://assets.exercism.org/images/exercises/killer-sudoku-helper/example2.png
[not-possible-img]: https://assets.exercism.org/images/exercises/killer-sudoku-helper/example3.png
[clover-puzzle]: https://sudokupad.app/HqTBn3Pr6R
[goodliffe-video]: https://youtu.be/c_NjEbFEeW0?t=1180
