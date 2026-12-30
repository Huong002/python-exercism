# Hướng dẫn

Nếu muốn chế tạo thứ gì đó bằng Raspberry Pi, có thể bạn sẽ dùng đến _điện trở_ (*resistors*).
Với bài tập này, bạn chỉ cần biết ba điều về chúng:

- Mỗi điện trở đều có một giá trị điện trở.
- Điện trở rất nhỏ - nhỏ đến mức nếu in giá trị điện trở lên thân thì rất khó đọc.
  Để giải quyết vấn đề này, nhà sản xuất in các vòng màu mã hoá lên điện trở để biểu thị giá trị điện trở của chúng.
- Mỗi vòng màu đóng vai trò như một chữ số của một con số.
  Ví dụ, nếu họ in một vòng màu nâu (giá trị 1) tiếp theo là một vòng màu xanh lá (giá trị 5), nó sẽ được chuyển thành số 15.
  Trong bài tập này, bạn sẽ tạo một chương trình hữu ích để không phải ghi nhớ giá trị của các vòng màu.
  Chương trình sẽ nhận đầu vào gồm 3 màu và xuất ra giá trị đúng tính theo ohm.
  Các vòng màu được mã hoá như sau:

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

Trong bài Resistor Color Duo, bạn đã giải mã hai màu đầu tiên.
Ví dụ: cam-cam cho giá trị chính là `33`.
Màu thứ ba cho biết cần thêm bao nhiêu số không vào sau giá trị chính.
Giá trị chính cộng thêm các số không cho chúng ta giá trị tính theo ohm.
Trong phạm vi bài tập này, bạn không cần quan tâm ohm thực chất là gì.
Ví dụ:

- orange-orange-black sẽ là 33 và không có số không nào, tức là 33 ohm.
- orange-orange-red sẽ là 33 và 2 số không, tức là 3300 ohm.
- orange-orange-orange sẽ là 33 và 3 số không, tức là 33000 ohm.

(Nếu bạn thích Toán, bạn có thể nghĩ về các số không đó như số mũ của 10.
Nếu không thích Toán, cứ hiểu đơn giản là số lượng số không.
Về bản chất chúng giống hệt nhau, chỉ là diễn đạt bằng ngôn ngữ thông thường thay vì thuật ngữ Toán học.)

Bài tập này yêu cầu chuyển đổi các màu thành một nhãn:

> "... ohms"

Vì vậy, đầu vào gồm `"orange", "orange", "black"` sẽ trả về:

> "33 ohms"

Khi gặp các điện trở lớn hơn, một [tiền tố hệ mét][metric-prefix] được dùng để chỉ độ lớn của ohm, chẳng hạn như "kiloohms".
Điều này tương tự như việc nói "2 kilometers" thay vì "2000 meters", hay "2 kilograms" thay cho "2000 grams".

Ví dụ, đầu vào gồm `"orange", "orange", "orange"` sẽ trả về:

> "33 kiloohms"

[metric-prefix]: https://en.wikipedia.org/wiki/Metric_prefix
