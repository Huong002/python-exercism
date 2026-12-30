# Gợi ý

## Tổng quan

Hãy nhớ rằng đây là một sản phẩm khả dụng tối thiểu ([MVP][mvp]).
Điều đó có nghĩa là bạn không cần làm quá cầu kỳ với việc xử lý lỗi hay các kịch bản "trường hợp biên" (*edge case*) khác nhau.
Bạn hoàn toàn có thể viết các hàm một cách đơn giản và trực diện.

Phần về dictionary trong [tài liệu hướng dẫn chính thức][dicts-docs] và [tài liệu tham khảo thư viện chính thức][mapping-types-dict] về kiểu mapping là những nguồn rất hữu ích để tìm hiểu thêm về tất cả các method này.

## 1. Thêm mặt hàng vào giỏ hàng của người dùng

- Bạn sẽ cần lặp qua từng mặt hàng trong `items_to_add`.
- Bạn có thể tránh lỗi `KeyError` khi thiếu key bằng cách dùng một [method][set-default] của `dict` nhận một _giá trị mặc định_ làm một trong các đối số (*argument*) của nó.
- Bạn cũng có thể làm điều tương tự một cách thủ công trong `loop` bằng cách kiểm tra và xử lý lỗi, nhưng dùng method của `dict` sẽ dễ hơn.

## 2. Đọc các mặt hàng từ ứng dụng ghi chú của người dùng

- Hãy nhớ rằng Python có method cho _mọi thứ_. Method này là một _classmethod_ giúp [điền sẵn các key vào một `dict`][fromkeys] một cách dễ dàng.
- Method này của `dict` trả về một _dictionary mới_, được điền sẵn các giá trị mặc định. Nếu không truyền giá trị nào, giá trị mặc định sẽ là `None`.

## 3. Cập nhật mục "Ý tưởng" công thức nấu ăn

- Đừng nghĩ quá phức tạp! Bài này có thể giải chỉ bằng **một** lời gọi method của `dict`.
- Từ khoá ở đây là... [_update_][update].

## 4. Sắp xếp các mặt hàng trong giỏ hàng của người dùng

- Bạn sẽ gọi method nào để lấy một [góc nhìn khả lặp (*iterable*) của các phần tử][items] trong dictionary?
- Nếu bạn có một `list` hoặc một `tuple`, bạn có thể dùng hàm [`built-in`][builtins] nào để sắp xếp chúng?
- Hàm built-in bạn cần là hàm trả về một _bản sao_ và không làm biến đổi đối tượng (*object*) gốc.

## 5. Gửi giỏ hàng của người dùng đến cửa hàng để xử lý đơn

- Tạo một dictionary mới, rỗng làm `fulfillment_cart` ở đây có thể rất tiện để thêm các mặt hàng vào.
- Dùng vòng lặp (`Looping`) duyệt qua các phần tử trong giỏ hàng có thể là cách trực tiếp nhất để truy cập dữ liệu ở đây.
- Bạn sẽ gọi method nào để lấy một [góc nhìn khả lặp chỉ gồm các key][keys] của dictionary?
- Hãy nhớ rằng bạn có thể lấy `value` của một key nhất định bằng cú pháp `<dict name>[<key_name>]`.
- Nếu bạn có một `list` hoặc một `tuple`, bạn có thể dùng hàm [`built-in`][builtins] nào để sắp xếp chúng?
- Hãy nhớ rằng hàm `built-in` đó có thể nhận thêm đối số tuỳ chọn `reverse=True`.

## 6. Cập nhật tồn kho cửa hàng theo đơn hàng người dùng đã đặt

- Có một method sẽ trả về cho bạn một góc nhìn khả lặp gồm các cặp (`key`, `value`) từ dictionary.
- Bạn có thể truy cập một phần tử trong _tuple lồng nhau_ bằng _ký hiệu ngoặc vuông_: `<tuple>[<nested_tuple>][<index_of_value>]`.
- Đừng quên kiểm tra nếu số lượng tồn kho giảm về 0, bạn sẽ cần ghi thêm thông báo "Out of Stock".

[builtins]: https://docs.python.org/3/library/functions.html
[dicts-docs]: https://docs.python.org/3/tutorial/datastructures.html#dictionaries
[fromkeys]: https://docs.python.org/3/library/stdtypes.html#dict.fromkeys
[items]: https://docs.python.org/3/library/stdtypes.html#dict.items
[keys]: https://docs.python.org/3/library/stdtypes.html#dict.keys
[mapping-types-dict]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[mvp]: https://en.wikipedia.org/wiki/Minimum_viable_product
[set-default]: https://docs.python.org/3/library/stdtypes.html#dict.setdefault
[update]: https://docs.python.org/3/library/stdtypes.html#dict.update
