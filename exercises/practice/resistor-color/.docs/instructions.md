# Hướng dẫn

Nếu muốn chế tạo thứ gì đó bằng Raspberry Pi, có thể bạn sẽ dùng đến _điện trở_ (*resistors*).
Với bài tập này, bạn cần biết hai điều về chúng:

- Mỗi điện trở đều có một giá trị điện trở.
- Điện trở rất nhỏ - nhỏ đến mức nếu in giá trị điện trở lên thân thì rất khó đọc.

Để giải quyết vấn đề này, nhà sản xuất in các vòng màu mã hoá lên điện trở để biểu thị giá trị điện trở của chúng.
Mỗi vòng màu có một vị trí và một giá trị số.

Hai vòng đầu tiên của một điện trở có sơ đồ mã hoá đơn giản: mỗi màu tương ứng với một chữ số.

Trong bài tập này, bạn sẽ tạo một chương trình hữu ích để không phải ghi nhớ giá trị của các vòng màu.

Các màu này được mã hoá như sau:

- black (đen): 0
- brown (nâu): 1
- red (đỏ): 2
- orange (cam): 3
- yellow (vàng): 4
- green (xanh lá): 5
- blue (xanh dương): 6
- violet (tím): 7
- grey (xám): 8
- white (trắng): 9

Mục tiêu của bài tập này là tạo ra cách:

- tra cứu giá trị số tương ứng với một vòng màu cụ thể
- liệt kê các màu vòng khác nhau

Các câu ghi nhớ (*mnemonics*) giúp ánh xạ màu sắc với con số, để khi lưu trong một mảng thì chúng trùng khớp với chỉ số của mình trong mảng:
Better Be Right Or Your Great Big Values Go Wrong.

Thông tin thêm về cách mã hoá màu trên điện trở có thể được tìm thấy trong [bài viết mã màu điện tử trên Wikipedia][e-color-code].

[e-color-code]: https://en.wikipedia.org/wiki/Electronic_color_code
