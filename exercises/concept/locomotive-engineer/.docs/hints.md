# Gợi ý

## Tổng quan

- Một hàm có thể được định nghĩa để nhận nhiều đối số (*argument*) đóng gói cùng nhau bằng cách dùng tham số (*parameter*) `*args` cho các đối số dạng `list` và `tuple`, hoặc tham số `**kwargs` cho các đối số dạng `dict`/từ khoá.
- Để đóng gói hoặc unpacking, hãy dùng toán tử `*` hoặc `**`.

## 1. Tạo danh sách tất cả các toa tàu

- Nhiều đối số trong tham số của hàm có thể được đóng gói bằng toán tử `*args`.

## 2. Sửa danh sách toa tàu

- Unpacking bằng toán tử `*` cho phép bạn trích xuất hai phần tử đầu tiên của một `list` trong khi vẫn giữ nguyên phần còn lại.
- Để thêm một `list` khác vào một `list` hiện có, bạn có thể dùng toán tử `*` để trải rộng `list` đó ra.

## 3. Thêm các điểm dừng còn thiếu

- Dùng `**kwargs` làm tham số hàm sẽ cho phép truyền vào số lượng đối số từ khoá tuỳ ý.
- Dùng `**<dict>` làm đối số sẽ unpacking một `dict` thành các đối số từ khoá.
- Bạn có thể đặt các đối số từ khoá trong `{}` hoặc `dict()`.
- Để lấy các giá trị ra khỏi một `dict`, bạn có thể dùng method `<dict>.values()`.

## 4. Mở rộng thông tin tuyến đường

- Dùng `**<dict>` làm đối số sẽ unpacking một `dict` thành các đối số từ khoá.
- Bạn có thể đặt các đối số từ khoá trong `{}` hoặc `dict()`.

## 5. Sửa bãi tập kết toa tàu

- `zip(*iterators)` có thể được dùng để chuyển vị một `list` lồng nhau.
- Để trích xuất dữ liệu từ các iterator đã zip, bạn có thể dùng vòng lặp `for`.
- Bạn cũng có thể unpacking các iterator đã zip bằng `*`.
`[*content] = zip(iterator_1, iterator_2)` sẽ giải nén `tuple` do `zip()` tạo ra thành một `list`.
