# Hướng dẫn

Bạn là người quản lý bàn (*Maître D'*) của một nhà hàng khách sạn.
Nhiệm vụ của bạn là quản lý việc sắp xếp chỗ ngồi cho phòng ăn dựa trên số ghế hiện có hôm nay, số lượng đặt trước và các khách vãng lai (*walk in*) hiện đang chờ được xếp chỗ.
Trong phạm vi bài tập này, chỗ ngồi được xếp theo ghế trống đầu tiên tìm thấy.

Trong bài tập này, bạn có 6 thử thách tổ chức phòng ăn khác nhau cần hoàn thành.

## 1. Tạo sơ đồ chỗ ngồi hôm nay

Định nghĩa hàm `new_seating_chart(<size=22>)` nhận một đối số (*argument*) `size` biểu thị số lượng ghế sẽ được bố trí trong phòng ăn hôm nay.
Nếu không có `size` nào được truyền vào, hàm phải trả về một sơ đồ chỗ ngồi gồm 22 ghế.
Giá trị của các ghế phải có giá trị giữ chỗ là `None` để biểu thị rằng chúng còn trống và có thể xếp cho khách.

## 2. Sắp xếp đặt bàn

Định nghĩa hàm `arrange_reservations(<guest_names>)` với 1 tham số (*parameter*) là một danh sách tên khách.
Danh sách này biểu thị số lượng người đã đặt chỗ trong phòng ăn hôm nay.

Hàm này phải trả về một `dict` sơ đồ chỗ ngồi có kích thước mặc định (22 ghế), với các vị khách được xếp vào ghế theo đúng thứ tự họ xuất hiện trong danh sách đặt trước.
Tất cả các ghế chưa được xếp phải được đặt thành `None`.
Nếu không có khách nào, hàm phải trả về một sơ đồ chỗ ngồi "trống" với tất cả các giá trị giữ chỗ là `None`.

```python
>>> arrange_reservations(guests=["Walter", "Frank", "Jenny", "Carol", "Alice", "George"])
...
{1: 'Walter', 2: 'Frank', 3: 'Jenny', 4: 'Carol', 5: 'Alice', 6: 'George', 7: None, 8: None, 9: None, 10: None, 11: None, 12: None, 13: None, 14: None, 15: None, 16: None, 17: None, 18: None, 19: None, 20: None, 21: None, 22: None}
```

## 3. Tìm tất cả các ghế "trống"

Định nghĩa hàm `find_all_available_seats(<seats>)` nhận 1 tham số (_một `dict` sơ đồ chỗ ngồi_) và trả về một `list` các số ghế đang trống cho những vị khách hiện đang chờ.
Nếu một ghế trống, nó sẽ có giá trị `None` trong `dict`.
Các ghế đã có người ngồi sẽ mang tên của vị khách.

```python
>>> seats = {1: None, 2: 'Frank', 3: 'Jenny', 4: None, 5: 'Alice', 6: 'George', 7: None, 8: 'Carol', 9: None, 10: None, 11: None, 12: 'Walter'}

>>> find_all_available_seats(seats)
[1,4,7,9,10,11]
```

## 4. Số chỗ ngồi trống hiện tại

Định nghĩa hàm `current_empty_seat_capacity(<seats>)` nhận 1 tham số - là `dict` các lượt đặt chỗ hiện có.
Hàm phải trả về tổng số ghế đang trống.

```python
>>> curr_empty_seat_capacity({1: "Occupied", 2: None, 3: "Occupied"})
1

>>> curr_empty_seat_capacity({1: "Occupied", 2: None, 3: None})
2
```

## 5. Chúng ta có nên đợi không?

Định nghĩa hàm `accommodate_waiting_guests(<seats>, <guests>)` nhận hai tham số.
Tham số đầu tiên sẽ là một `dict` sơ đồ chỗ ngồi.
Tham số thứ hai sẽ là một `list` các vị khách "vãng lai" đến bất ngờ.
Trước tiên, bạn cần tìm xem có bao nhiêu ghế còn trống và liệu bạn có thể xếp chỗ cho những vị khách không báo trước này vào lúc này hay không.

Nếu bạn không có đủ ghế, hãy trả về `dict` sơ đồ chỗ ngồi nguyên vẹn.

Nếu *có* đủ ghế trống, hãy xếp chỗ cho các vị khách vào sơ đồ chỗ ngồi và trả về sơ đồ đã được cập nhật.
**Mẹo:** Bạn có thể dùng các hàm đã định nghĩa trước đó để thực hiện các phép tính cho mình.

```python
# Guests cannot be accommodated.
>>> starting_reservations = {1: 'Carol', 2: 'Alice', 3: 'George', 4: None, 5: None, 6: None, 7: 'Frank', 8: 'Walter'}
>>> accommodate_guests(starting_reservations, ["Mort", "Suze", "Phillip", "Tony"])
...
{1: 'Carol', 2: 'Alice', 3: 'George', 4: None, 5: None, 6: None, 7: 'Frank', 8: 'Walter'}


# Guests can be accommodated.
>>> starting_reservations = {1: None, 2: None, 3: None, 4: 'Carol', 5: 'Alice', 6: 'George', 7: None, 8: None, 9: None, 10: None, 11: None, 12: None, 13: None, 14: None, 15: None, 16: None, 17: None, 18: 'Frank', 19:  'Jenny', 20: None, 21: None, 22: 'Walter'}
>>> accommodate_guests(starting_reservations, ["Mort", "Suze", "Phillip", "Tony"])
...
{1: 'Mort', 2: 'Suze', 3: 'Phillip', 4: 'Carol', 5: 'Alice', 6: 'George', 7: 'Tony', 8: None, 9: None, 10: None, 11: None, 12: None, 13: None, 14: None, 15: None, 16: None, 17: None, 18: 'Frank', 19: 'Jenny', 20: None, 21: None, 22: 'Walter'}
```

## 6. Trả ghế trống

Định nghĩa hàm `empty_seats(<seats>, <seat_numbers>)` nhận hai tham số.
Tham số đầu tiên sẽ là một `dict` sơ đồ chỗ ngồi.
Tham số thứ hai là một danh sách các số ghế bạn cần "giải phóng" hoặc làm trống -- nghĩa là bạn cần gán giá trị của số ghế đó thành `None`.

Trả về `dict` các ghế sau khi đã cập nhật giá trị cho các ghế cần làm trống.

```python
>>> empty_seats(seats={1: "Alice", 2: None, 3: "Bob", 4: "George", 5: "Gloria"}, seat_numbers=[5,3,1])
{1: None, 2: None, 3: None, 4: "George", 5: None}
```
