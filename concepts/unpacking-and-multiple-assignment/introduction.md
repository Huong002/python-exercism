# Unpacking và gán nhiều biến

Unpacking là thao tác trích xuất các phần tử của một tập hợp, chẳng hạn như `list`, `tuple`, hoặc `dict`, thông qua vòng lặp.
Các giá trị đã được unpack sau đó có thể được gán cho các biến trong cùng một câu lệnh (*statement*).
Một ví dụ rất phổ biến cho hành vi này là `for item in list`, trong đó `item` lần lượt nhận giá trị của từng phần tử trong `list` xuyên suốt vòng lặp.

[Gán nhiều biến (*multiple assignment*)][multiple assignment] là khả năng gán nhiều biến cho các giá trị đã được unpack trong cùng một câu lệnh.
Điều này giúp mã nguồn ngắn gọn và dễ đọc hơn, được thực hiện bằng cách phân tách các biến cần gán bằng dấu phẩy như `first, second, third = (1,2,3)` hoặc `for index, item in enumerate(iterable)`.

Các toán tử đặc biệt `*` và `**` thường được dùng trong ngữ cảnh unpacking.
`*` có thể dùng để kết hợp nhiều `list`/`tuple` thành một `list`/`tuple` duy nhất bằng cách _unpack_ từng phần tử vào một `list`/`tuple` chung mới.
`**` có thể dùng để kết hợp nhiều dictionary thành một dictionary duy nhất bằng cách _unpack_ từng phần tử vào một `dict` chung mới.

Khi toán tử `*` được dùng mà không đi kèm một tập hợp, nó sẽ _pack_ một số giá trị vào một `list`.
Điều này thường được dùng trong gán nhiều biến để gom tất cả các phần tử "dư lại" không có biến riêng vào một biến duy nhất.

Trong Python, bạn cũng có thể tận dụng hành vi unpacking/packing này khi dùng hoặc định nghĩa các hàm nhận số lượng tuỳ ý đối số vị trí hoặc đối số từ khoá.
Bạn sẽ thường thấy các tham số "đặc biệt" này được định nghĩa là `def some_function(*args, **kwargs)` và các đối số "đặc biệt" được truyền vào dưới dạng `some_function(*some_tuple, **some_dict)`.

~~~~exercism/caution
`*<variable_name>` và `**<variable_name>` không nên bị nhầm lẫn với `*` và `**`.
Trong khi `*` và `**` lần lượt được dùng cho phép nhân và phép luỹ thừa, thì `*<variable_name>` và `**<variable_name>` được dùng làm toán tử packing và unpacking.
~~~~

[multiple assignment]: https://www.geeksforgeeks.org/assigning-multiple-variables-in-one-line-in-python/
