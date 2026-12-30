# Gợi ý

## 1. Tạo lớp Alien

- Hãy nhớ rằng `object methods` luôn nhận `self` làm tham số (*parameter*) đầu tiên.
- Hãy nhớ đặt hai dấu gạch dưới ở _cả hai_ bên của `__init__()`.
- Biến thể hiện (instance variable) là duy nhất đối với từng thể hiện `class` (_đối tượng_) sở hữu nó.
- Biến lớp (class variable) dùng chung cho tất cả các thể hiện của một `class`.

## 2. Phương thức `hit`

- Hãy nhớ rằng `object methods` luôn nhận `self` làm tham số đầu tiên.
- Bạn có thể chọn cho phép lượng máu của người ngoài hành tinh giảm xuống dưới 0 hoặc giữ cho nó không xuống dưới 0.

## 3. Phương thức `is_alive`

- Hãy nhớ rằng `object methods` luôn nhận `self` làm tham số đầu tiên.
- 0 có thể không phải là điều kiện "chết" duy nhất, tuỳ thuộc vào cách bạn triển khai `hit()`.

## 4. Phương thức `teleport`

- Hãy nhớ rằng `object methods` luôn nhận `self` làm tham số đầu tiên.
- Bạn có thể cập nhật các `attribute` của thể hiện từ bên trong một `method` bằng cú pháp `self.<attribute> = <new attribute value>`.

## 5. Phương thức `collision_detection`

- Hãy nhớ rằng `object methods` luôn nhận `self` làm tham số đầu tiên.
- `method` này có vẻ là nơi tuyệt vời để dùng một kiểu giữ chỗ nào đó…

## 6. Bộ đếm Alien

- Các `attribute` của lớp dùng chung cho tất cả các thể hiện của một `class`.
- Lý tưởng nhất là bộ đếm này sẽ tăng lên mỗi khi ai đó _tạo một Alien mới_.
- Bạn có thể thay đổi `attribute` của lớp từ một `method` thể hiện bằng cách dùng _tên lớp_: `Alien.<class attribute name>`.
- `__init__()` được xem là một `method` thể hiện vì nó _khởi tạo một đối tượng mới_.

## 7. Tạo đối tượng

- Một `tuple` sẽ là một tham số _đơn_.
- Hàm khởi tạo Alien nhận _2 tham số_.
- `unpacking` những gì ở _bên trong_ `tuple` sẽ cho ra hai tham số.
- Hàm độc lập nằm ở bên ngoài `class`.
