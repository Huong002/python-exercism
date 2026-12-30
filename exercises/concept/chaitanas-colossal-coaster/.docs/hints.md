# Tổng quan

- Hãy đảm bảo bạn nắm vững cách tạo và cập nhật `list`.
- [Tài liệu Python về `lists`][python lists] có thể rất hữu ích.
- [Phần hướng dẫn Python về `lists`][more on lists] cũng là một nguồn tham khảo tốt.

## 1. Thêm tôi vào hàng đợi

- Một câu lệnh (*statement*) `if-else` có thể giúp bạn xác định loại vé đang xử lý.
- Sau đó bạn có thể dùng `append()` để thêm người đó vào hàng đợi dựa theo loại vé.

## 2. Bạn bè tôi đang ở đâu?

- Bạn cần tìm `index()` của tên người bạn trong hàng đợi.

## 3. Tôi có thể vào đứng cùng họ không?

- Vì bạn đã biết `index()`, bạn có thể dùng `insert()` để chèn người đó vào hàng đợi tại vị trí đó.

## 4. Kẻ xấu tính trong hàng đợi

- Bạn đã biết tên kẻ xấu tính, nên bạn có thể dùng `remove()` để xoá người đó khỏi hàng đợi.

## 5. Người trùng tên

- Dùng `count()` để đếm số lần xuất hiện của `name` trong hàng đợi có thể là một cách hay ở đây.

## 6. Loại bỏ người cuối cùng

- Dù bạn có thể dùng `remove()` để xoá người đó theo tên, nhưng dùng `pop()` để lấy họ ra có thể nhanh hơn.

## 7. Sắp xếp danh sách hàng đợi

- Đừng quên rằng bạn cần tránh làm biến đổi hàng đợi gốc và làm mất thứ tự ban đầu của nó.
- Khi đã có bản sao từ `copy()`, việc gọi `sort()` sẽ rất đơn giản.
- Chúng ta cần sắp xếp _tăng dần_, hay _theo thứ tự bảng chữ cái từ a-z_.

[python lists]: https://docs.python.org/3.11/library/stdtypes.html#list
[more on lists]: https://docs.python.org/3.11/tutorial/datastructures.html#more-on-lists
