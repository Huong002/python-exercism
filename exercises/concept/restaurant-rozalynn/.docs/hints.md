# Gợi ý

## Tổng quan

- Trong Python, `None` thường được dùng làm giá trị giữ chỗ (*placeholder*) để biểu thị việc **thiếu giá trị** cho một biến, đối tượng, hoặc đối số (*argument*).

## 1. Tạo sơ đồ chỗ ngồi mới

Hãy nhớ rằng trước tiên bạn cần tạo một `dict` rỗng.
Tiếp theo, điền các *key* của `dict` bằng số lượng ghế còn trống và đặt *value* của chúng thành một **giá trị giữ chỗ** để biểu thị rằng các ghế đó còn trống và chưa được xếp khách.

## 2. Sắp xếp đặt bàn

- Nếu chưa có danh sách khách, bạn sẽ muốn trả về một `new_seating_chart()` chứa đầy các giá trị giữ chỗ.
Một `default argument` cho hàm của bạn có thể hữu ích ở đây.
Nếu đã có danh sách khách, bạn có thể bắt đầu với một `new_seating_chart()`, sau đó lặp từ 1 đến số lượng khách và xếp họ vào các ghế theo thứ tự.

## 3. Tìm tất cả các ghế còn trống

- Bạn có thể lặp qua tất cả các cặp (key, value) trong một `dict` bằng cách gọi `dict.items()`.
Bạn có thể kiểm tra xem một biến hoặc giá trị có phải là `None` hay không thông qua một `if statement` -- `if var is None` sẽ trả về `True` nếu giá trị là `None`.
Bạn có thể thêm phần tử vào một `list` bằng cách gọi `list.append()`.

## 4. Số chỗ ngồi còn trống hiện tại

- Bạn có thể lặp qua tất cả các giá trị trong đối tượng `dict` bằng cách gọi `dict.values()`.
Các ghế được coi là còn trống khi giá trị của chúng là `None`.

## 5. Xếp chỗ cho khách đang chờ

- Bạn cần tìm số ghế trống hiện tại và kiểm tra xem nó có lớn hơn hoặc bằng số khách đang chờ hay không.
Nếu có thể xếp chỗ cho khách, bạn sẽ cần gọi `find_all_available_seats()` để lấy danh sách số ghế mà bạn có thể xếp khách vào.
Hãy nhớ rằng `range()` có thể nhận bất kỳ số nào làm đối số, **bao gồm cả** con số trả về khi gọi `len()` trên một `list`.
Ngoài ra, hãy nhớ rằng việc dùng `list[index_number]` sẽ trả về **giá trị** nằm tại **chỉ số** bên trong dấu ngoặc vuông.

## 6. Trả ghế trống

- Với sơ đồ chỗ ngồi `dict` và một `list` các số ghế, bạn sẽ muốn đánh dấu ghế đó giờ đã trống cho khách khác bằng cách thay tên khách bằng giá trị giữ chỗ.
Việc lặp qua danh sách số ghế và tìm các ghế đó trong `dict` có thể hữu ích ở đây.
