# Gợi ý

## Chung

- [Hướng dẫn về Dictionary trong Python][dict-tutorial] là một điểm bắt đầu tuyệt vời.
- Tài liệu Python về [Kiểu ánh xạ - dicts][dict docs] cũng rất hữu ích.

## 1. Tạo kho hàng từ một danh sách

- Bạn cần dùng một [vòng lặp for][for-loop] để duyệt qua danh sách vật phẩm, sau đó chèn từng vật phẩm vào `dict` nếu chưa có và tăng số lượng bằng cách truy cập qua khoá của `dict`.
- Bạn có thể sử dụng [`dict.setdefault`][dict setdefault] để đảm bảo giá trị đã được thiết lập trước khi tăng số lượng vật phẩm.
- Hàm này cần [return][return-keyword] một `dict`.

## 2. Thêm vật phẩm từ danh sách vào một dictionary đã có

- Bạn cần dùng một [vòng lặp for][for-loop] để duyệt qua danh sách vật phẩm, sau đó chèn từng vật phẩm nếu chưa có trong `dict` và [tăng][increment] số lượng bằng cách truy cập qua khoá của `dict`.
- Bạn có thể sử dụng [`dict.setdefault`][dict setdefault] để đảm bảo giá trị đã được thiết lập trước khi tăng số lượng vật phẩm.
- Hàm `add_items` có thể được gọi từ hàm `create_inventory` với tham số (*parameter*) là một `dict` rỗng.
- Hàm này cần [return][return-keyword] một `dict`.

## 3. Giảm số lượng vật phẩm trong kho hàng

- Bạn cần dùng [vòng lặp for][for-loop] để duyệt qua danh sách vật phẩm, nếu số lượng vật phẩm khác `0` thì [giảm][decrement] số lượng hiện tại đi 1.
- Bạn có thể dùng phép kiểm tra `key in dict` (trả về `True` nếu khoá tồn tại) để đảm bảo giá trị có trong `dict` trước khi giảm số lượng vật phẩm.
- Hàm này cần [return][return-keyword] một `dict`.

## 4. Xoá hoàn toàn một vật phẩm khỏi kho hàng

- Nếu vật phẩm có trong `dict`, hãy [xoá nó][dict-pop].
- Nếu vật phẩm không có trong `dict`, không làm gì cả.
- Hàm này cần [return][return-keyword] một `dict`.

## 5. Trả về nội dung của kho hàng

- Bạn cần dùng [vòng lặp for][for-loop] trên kho hàng và nếu số lượng vật phẩm lớn hơn `0` thì thêm `tuple` tương ứng vào một `list`.
- Bạn có thể sử dụng [`dict.items()`][dict items] để duyệt đồng thời cả tên vật phẩm và giá trị, `items()` trả về một `tuple` mà bạn có thể dùng trực tiếp hoặc tách giá trị nếu cần.
- Hàm này cần [return][return-keyword] một [list][list] các [tuple][tuples].

[decrement]: https://www.w3schools.com/python/gloss_python_assignment_operators.asp
[dict docs]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[dict items]: https://docs.python.org/3/library/stdtypes.html#dict.items
[dict setdefault]: https://www.w3schools.com/python/ref_dictionary_setdefault.asp
[dict-pop]: https://www.w3schools.com/python/ref_dictionary_pop.asp
[dict-tutorial]: https://docs.python.org/3/tutorial/datastructures.html#dictionaries
[for-loop]: https://docs.python.org/3/tutorial/controlflow.html#for-statements
[increment]: https://www.w3schools.com/python/gloss_python_assignment_operators.asp
[list]: https://docs.python.org/3/tutorial/introduction.html#lists
[return-keyword]: https://www.w3schools.com/python/ref_keyword_return.asp
[tuples]: https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences
