# Hướng dẫn

Trong bài tập này, bạn sẽ tạo một chương trình hữu ích để không phải ghi nhớ giá trị của các vòng màu.
Chương trình sẽ nhận đầu vào gồm 1, 4 hoặc 5 màu và xuất ra giá trị đúng tính theo ohm.
Các vòng màu được mã hoá như sau:

| Màu    | Giá trị |
| ------ | ------- |
| Black  | 0       |
| Brown  | 1       |
| Red    | 2       |
| Orange | 3       |
| Yellow | 4       |
| Green  | 5       |
| Blue   | 6       |
| Violet | 7       |
| Grey   | 8       |
| White  | 9       |

Trong bài [`Resistor Color Trio`][resistor-color-trio-exercise], bạn đã giải mã ba vòng màu đầu tiên.
Ví dụ: cam-cam-nâu được chuyển thành giá trị chính `330`.
Trong bài tập này, bạn sẽ cần thêm _sai số_ (*tolerance*) vào bài toán.
Sai số là mức chênh lệch tối đa mà một giá trị có thể cao hơn hoặc thấp hơn giá trị chính.
Ví dụ: nếu vòng cuối cùng là màu xanh lá, sai số tối đa sẽ là `±0.5%`.

Vòng sai số sẽ có một trong các giá trị sau:

| Màu    | Sai số  |
| ------ | ------: |
| Grey   |  ±0,05% |
| Violet |  ±0,10% |
| Blue   |  ±0,25% |
| Green  |  ±0,50% |
| Brown  |  ±1,00% |
| Red    |  ±2,00% |
| Gold   |  ±5,00% |
| Silver | ±10,00% |

Điện trở bốn vòng được cấu tạo như sau:

| Band_1  | Band_2  | Band_3     | Band_4    |
| ------- | ------- | ---------- | --------- |
| Value_1 | Value_2 | Multiplier | Tolerance |

Ví dụ:

- orange-orange-brown-green sẽ là `330` ohm với sai số `±0.5%`.
- orange-orange-red-grey sẽ là `3300` ohm với sai số `±0.05%`.

Điểm khác biệt giữa điện trở bốn vòng và năm vòng là điện trở năm vòng có thêm một vòng để biểu thị giá trị chính xác hơn.

| Band_1  | Band_2  | Band_3  | Band_4     | Band_5    |
| ------- | ------- | ------- | ---------- | --------- |
| Value_1 | Value_2 | Value_3 | Multiplier | Tolerance |

Ví dụ:

- orange-orange-orange-black-green sẽ là `333` ohm với sai số `±0.5%`.
- orange-red-orange-blue-violet sẽ là `323 million` ohm với sai số `±0.1%`.

Ngoài ra còn có điện trở một vòng.
Điện trở một vòng chỉ có màu đen với giá trị là 0.

Chương trình của bạn cần chuyển đổi một `list` đầu vào gồm các màu vòng điện trở thành một nhãn:

"... ohms ±...%"

Vì vậy, một `list` đầu vào là `["orange", "orange", "black", "green"]` sẽ trả về:

"33 ohms ±0,5%"

Khi có hàng nghìn ohm, chúng ta gọi là "kiloohms".
Điều này tương tự như việc nói "kilometer" cho 1000 mét và "kilograms" cho 1000 gam.

Vì vậy, một `list` đầu vào là `["orange", "orange", "orange", "grey"]` sẽ trả về:

"33 kiloohms ±0,05%"

Khi có hàng triệu ohm, chúng ta gọi là "megaohms".

Vì vậy, một `list` đầu vào là `["orange", "orange", "blue", "red"]` sẽ trả về:

"33 megaohms ±2%"

[resistor-color-trio-exercise]: https://exercism.org/tracks/python/exercises/resistor-color-trio
