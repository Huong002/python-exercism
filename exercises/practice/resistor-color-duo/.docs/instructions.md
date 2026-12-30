# Hướng dẫn

Nếu muốn chế tạo thứ gì đó bằng Raspberry Pi, có lẽ bạn sẽ dùng đến _điện trở_.
Đối với bài tập này, bạn cần biết hai điều về chúng:

- Mỗi điện trở có một giá trị điện trở.
- Điện trở rất nhỏ - nhỏ đến mức nếu in giá trị điện trở lên chúng thì sẽ rất khó đọc.

Để khắc phục vấn đề này, các nhà sản xuất in các vạch màu lên điện trở để biểu thị giá trị điện trở của chúng.
Mỗi vạch có một vị trí và một giá trị số.

2 vạch đầu tiên của điện trở có cách mã hoá đơn giản: mỗi màu ánh xạ tới một chữ số duy nhất.
Ví dụ, nếu họ in một vạch màu nâu (giá trị 1) tiếp theo là một vạch màu xanh lá (giá trị 5), nó sẽ tương ứng với số 15.

Trong bài tập này, bạn sẽ tạo một chương trình hữu ích để không phải ghi nhớ giá trị của các vạch màu.
Chương trình sẽ nhận đầu vào là các tên màu và xuất ra một số có hai chữ số, ngay cả khi đầu vào có nhiều hơn hai màu!

Màu của các vạch được mã hoá như sau:

- black: 0
- brown: 1
- red: 2
- orange: 3
- yellow: 4
- green: 5
- blue: 6
- violet: 7
- grey: 8
- white: 9

Từ ví dụ trên:
brown-green phải trả về 15, và
brown-green-violet cũng phải trả về 15, bỏ qua màu thứ ba.
