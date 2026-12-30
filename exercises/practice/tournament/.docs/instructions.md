# Hướng dẫn

Tổng hợp kết quả của một giải đấu bóng đá nhỏ.

Dựa trên một tệp đầu vào chứa thông tin đội nào đã đấu với đội nào và kết quả ra sao, hãy tạo một tệp có bảng như sau:

```text
Team                           | MP |  W |  D |  L |  P
Devastating Donkeys            |  3 |  2 |  1 |  0 |  7
Allegoric Alaskans             |  3 |  2 |  0 |  1 |  6
Blithering Badgers             |  3 |  1 |  0 |  2 |  3
Courageous Californians        |  3 |  0 |  1 |  2 |  1
```

Những chữ viết tắt đó có nghĩa là gì?

- MP: Số trận đã đấu
- W: Số trận thắng
- D: Số trận hoà
- L: Số trận thua
- P: Điểm số

Một trận thắng mang lại cho đội 3 điểm.
Một trận hoà được 1 điểm.
Một trận thua được 0 điểm.

Kết quả được sắp xếp theo điểm số giảm dần.
Trong trường hợp bằng điểm, các đội được sắp xếp theo thứ tự bảng chữ cái.

## Đầu vào

Chương trình tổng hợp của bạn sẽ nhận dữ liệu đầu vào trông như sau:

```text
Allegoric Alaskans;Blithering Badgers;win
Devastating Donkeys;Courageous Californians;draw
Devastating Donkeys;Allegoric Alaskans;win
Courageous Californians;Blithering Badgers;loss
Blithering Badgers;Devastating Donkeys;loss
Allegoric Alaskans;Courageous Californians;win
```

Kết quả của trận đấu đề cập đến đội đầu tiên được liệt kê.
Vì vậy dòng này:

```text
Allegoric Alaskans;Blithering Badgers;win
```

có nghĩa là Allegoric Alaskans đã thắng Blithering Badgers.

Dòng này:

```text
Courageous Californians;Blithering Badgers;loss
```

có nghĩa là Blithering Badgers đã thắng Courageous Californians.

Và dòng này:

```text
Devastating Donkeys;Courageous Californians;draw
```

có nghĩa là Devastating Donkeys và Courageous Californians đã hoà nhau.
