# Hướng dẫn

Conda Airlines là hãng hàng không lớn nhất thế giới lập trình, với hơn 10.000 chuyến bay mỗi ngày!

Hiện tại họ đang phân toàn bộ chỗ ngồi cho hành khách bằng tay; việc này cần được tự động hoá.

Họ nhờ _bạn_ tạo ra phần mềm để tự động phân chỗ ngồi cho hành khách.
Họ yêu cầu phần mềm của bạn phải tiết kiệm bộ nhớ và có hiệu năng tốt.

## 1. Tạo ký tự ghế ngồi

Conda muốn tạo các ký tự ghế ngồi cho máy bay của họ.
Một máy bay gồm nhiều hàng ghế.
Mỗi hàng có _4 ghế_.
Các ghế trong mỗi hàng luôn được đặt tên là `A`, `B`, `C` và `D`.
Ghế đầu tiên trong hàng là `A`, ghế thứ hai là `B`, và cứ thế tiếp tục.
Sau khi đến `D`, ký tự cần quay lại bắt đầu từ `A`.

Hãy triển khai hàm `generate_seat_letters(<number>)` nhận vào một `int` cho biết số lượng ký tự ghế cần tạo.
Hàm sau đó trả về một đối tượng _khả lặp_ (*iterable*) chứa các ký tự ghế.

```python
>>> letters = generate_seat_letters(4)
>>> next(letters)
"A"
>>> next(letters)
"B"
```

## 2. Tạo số ghế

Conda muốn có một hệ thống có thể tạo ra một số lượng ghế nhất định cho máy bay của họ.
Mỗi máy bay có _4 ghế_ trên mỗi hàng.
Các hàng được đánh số bắt đầu từ `1` và tăng dần.
Các ghế cần được sắp xếp theo thứ tự như: `1A`, `1B`, `1C`, `1D`, `2A`, `2B`, `2C`, `2D`, `3A`, `3B`, `3C`, `3D`, ...

Dưới đây là một ví dụ:

|      x      |  1  |  2  |
| :---------: | :-: | :-: |
|     Row     |  5  | 21  |
| Seat letter |  A  |  D  |
|   Result    | 5A  | 21D |

Nhiều hãng hàng không không có _hàng_ số 13 trên chuyến bay vì quan niệm mê tín của hành khách.
Conda Airlines cũng theo quy ước này, vì vậy hãy đảm bảo bạn _không_ tạo ghế cho _hàng_ số 13.

Hãy triển khai hàm `generate_seats(<number>)` nhận vào một `int` cho biết số lượng ghế cần tạo.
Hàm sau đó trả về một đối tượng _khả lặp_ chứa các ghế đã tạo.

```python
>>> seats = generate_seats(10)
>>> next(seats)
"1A"
>>> next(seats)
"1B"
```

## 3. Phân chỗ ngồi cho hành khách

Giờ bạn đã có hàm tạo ghế, bạn có thể dùng nó để phân chỗ ngồi cho hành khách.

Hãy triển khai hàm `assign_seats(<passengers>)` nhận vào một `list` tên hành khách.
Hàm sau đó trả về một _dictionary_ với `passenger` làm _key_ và `seat_number` làm _value_.

```python
>>> passengers = ['Jerimiah', 'Eric', 'Bethany', 'Byte', 'SqueekyBoots', 'Bob']

>>> assign_seats(passengers)
{'Jerimiah': '1A', 'Eric': '1B', 'Bethany': '1C', 'Byte': '1D', 'SqueekyBoots': '2A', 'Bob': '2B'}
```

## 4. Mã vé

Conda Airlines muốn có một mã duy nhất cho mỗi vé.
Vì họ là một hãng hàng không lớn, họ có rất nhiều chuyến bay.
Điều này có nghĩa là sẽ có nhiều chuyến bay dùng chung cùng một số ghế.
Họ muốn bạn tạo ra một hệ thống sinh mã vé duy nhất dưới dạng chuỗi (*string*) dài _12_ ký tự.

Mã này bắt đầu bằng `assigned_seat`, tiếp theo là `flight_id`.
Phần còn lại của mã được điền bằng các chữ số `0s`.

Hãy triển khai hàm `generate_codes(<seat_numbers>, <flight_id>)` nhận vào một `list` gồm `seat_numbers` và một `string` chứa mã chuyến bay.
Hàm sau đó trả về một `generator` lần lượt `yield` từng `ticket_number`.

```python
>>> seat_numbers = ['1A', '17D']
>>> flight_id = 'CO1234'
>>> ticket_ids = generate_codes(seat_numbers, flight_id)

>>> next(ticket_ids)
'1ACO12340000'
>>> next(ticket_ids)
'17DCO1234000'
```
