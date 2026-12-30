# Gợi ý

## Chung

## 1. Theo dõi các ván Poker

- List trong Python có thể được [khởi tạo][constructed] theo nhiều cách.
- Hàm này cần [trả về][return] một `list`.

## 2. Gom tất cả các ván vào cùng một nơi

- Các kiểu tuần tự như `list` hỗ trợ một số [thao tác thông dụng][common sequence operations].
- Hàm này cần [trả về][return] một `list`.

## 3. Tìm các ván trước đó

- Các kiểu tuần tự như `list` hỗ trợ một số [thao tác thông dụng][common sequence operations].
- Hàm này cần [trả về][return] một `bool`.

## 4. Tính trung bình giá trị lá bài

- Để tính trung bình, hàm này cần đếm số phần tử có trong `list` và cộng tổng giá trị của chúng. Sau đó, trả về tổng chia cho số lượng phần tử.

## 5. Các cách tính trung bình khác

- Các kiểu tuần tự như `list` hỗ trợ một số [thao tác thông dụng][common sequence operations].
- Để truy cập một phần tử, hãy dùng cú pháp ngoặc vuông (`<list>[]`).
- Hãy nhớ rằng phần tử đầu tiên của `list` nằm ở chỉ số 0 tính từ bên **trái**.
- Trong Python, chỉ số âm bắt đầu từ -1 tính từ bên **phải**. Điều này có nghĩa là bạn có thể tìm phần tử cuối cùng của `list` bằng `<list>[-1]`.
- Hãy nghĩ xem bạn có thể tái sử dụng code từ những hàm đã triển khai hay không.

## 6. Thêm các kỹ thuật tính trung bình

- Các kiểu tuần tự như `list` đã hỗ trợ một số [thao tác thông dụng][common sequence operations].
- Hãy cân nhắc tái sử dụng code từ các hàm bạn vừa triển khai.
- Cú pháp slice hỗ trợ _giá trị bước nhảy_ (`<list>[<start>:<stop>:<step>]`).

## 7. Luật ván thưởng

- List có tính _khả biến (*mutable*)_. Sau khi tạo một `list`, bạn có thể sửa đổi, xoá hoặc thêm bất kỳ kiểu phần tử nào tuỳ ý.
- Python cung cấp rất nhiều [cách để sửa đổi `lists`][ways to modify `lists`].


[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[constructed]: https://docs.python.org/3/library/stdtypes.html#list
[return]: https://www.w3schools.com/python/ref_keyword_return.asp
[ways to modify `lists`]: https://realpython.com/python-lists-tuples/#lists-are-mutable
