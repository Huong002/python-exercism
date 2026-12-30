# Gợi ý

## Tổng quan

- [Set][sets] là tập hợp khả biến (*mutable*), không có thứ tự và không chứa phần tử trùng lặp.
- `set` có thể chứa bất kỳ kiểu dữ liệu (*data type*) nào, miễn là mọi phần tử đều [hashable][hashable].
- `set` là kiểu [khả lặp (*iterable*)][iterable].
- `set` thường được dùng nhất để nhanh chóng loại bỏ phần tử trùng lặp trong các tập hợp khác hoặc để kiểm tra tư cách thành viên.
- `set` cũng hỗ trợ các phép toán tập hợp như `union`, `intersection`, `difference`, và `symmetric difference`.

## 1. Dọn dẹp nguyên liệu món ăn

- Hàm tạo `set()` có thể nhận bất kỳ kiểu [khả lặp][iterable] nào làm đối số (*argument*).
  [concept: lists](/tracks/python/concepts/lists) là kiểu khả lặp.
- Lưu ý: [concept: tuples](/tracks/python/concepts/tuples) có thể được tạo bằng `(<element_1>, <element_2>)` hoặc thông qua hàm tạo `tuple()`.

## 2. Cocktail và mocktail

- Một `set` được gọi là _rời nhau_ (disjoint) với một `set` khác nếu hai tập không có phần tử nào chung.
- Hàm tạo `set()` có thể nhận bất kỳ kiểu [khả lặp][iterable] nào làm đối số.
  [concept: lists](/tracks/python/concepts/lists) là kiểu khả lặp.
- Trong Python, [concept: strings](/tracks/python/concepts/strings) có thể được nối bằng dấu `+`.

## 3. Phân loại món ăn

- Dùng [concept: loops](/tracks/python/concepts/loops) để lặp qua các nhóm món ăn có sẵn có thể hữu ích ở đây.
- Nếu tất cả phần tử của `<set_1>` đều nằm trong `<set_2>`, thì `<set_1> <= <set_2>`.
- Method tương đương với `<=` là `<set>.issubset(<iterable>)`.
- [concept: tuples](/tracks/python/concepts/tuples) có thể chứa bất kỳ kiểu dữ liệu nào, kể cả các `tuple` khác.
  `tuple` có thể được tạo bằng `(<element_1>, <element_2>)` hoặc thông qua hàm tạo `tuple()`.
- Các phần tử trong [concept: tuples](/tracks/python/concepts/tuples) có thể được truy cập từ bên trái bằng chỉ số bắt đầu từ 0, hoặc từ bên phải bằng chỉ số bắt đầu từ -1.
- Hàm tạo `set()` có thể nhận bất kỳ kiểu [khả lặp][iterable] nào làm đối số.
  [concept: lists](/tracks/python/concepts/lists) là kiểu khả lặp.
- [concept: strings](/tracks/python/concepts/strings) có thể được nối bằng dấu `+`.

## 4. Gắn nhãn chất gây dị ứng và thực phẩm hạn chế

- Phép _giao_ (intersection) của `set` là các phần tử chung giữa `<set_1>` và `<set_2>`.
- Method tương đương với `&` là `<set>.intersection(<iterable>)`.
- Các phần tử trong [concept: tuples](/tracks/python/concepts/tuples) có thể được truy cập từ bên trái bằng chỉ số bắt đầu từ 0, hoặc từ bên phải bằng chỉ số bắt đầu từ -1.
- Hàm tạo `set()` có thể nhận bất kỳ kiểu [khả lặp][iterable] nào làm đối số.
  [concept: lists](/tracks/python/concepts/lists) là kiểu khả lặp.
- [concept: tuples](/tracks/python/concepts/tuples) có thể được tạo bằng `(<element_1>, <element_2>)` hoặc thông qua hàm tạo `tuple()`.

## 5. Tổng hợp "danh sách tổng" nguyên liệu

- Phép _hợp_ (union) của `set` là nơi `<set_1`> và `<set_2>` được gộp thành một `set` duy nhất.
- Method tương đương với `|` là `<set>.union(<iterable>)`.
- Dùng [concept: loops](/tracks/python/concepts/loops) để lặp qua các món ăn khác nhau có thể hữu ích ở đây.

## 6. Tách món khai vị để phục vụ trên khay

- Phép _hiệu_ (difference) của `set` là nơi các phần tử của `<set_2>` được loại bỏ khỏi `<set_1>`, ví dụ `<set_1> - <set_2>`.
- Method tương đương với `-` là `<set>.difference(<iterable>)`.
- Hàm tạo `set()` có thể nhận bất kỳ kiểu [khả lặp][iterable] nào làm đối số.
  [concept: lists](/tracks/python/concepts/lists) là kiểu khả lặp.
- Hàm tạo [concept: list](/tracks/python/concepts/lists) có thể nhận bất kỳ kiểu [khả lặp][iterable] nào làm đối số.
  `set` là kiểu khả lặp.

## 7. Tìm nguyên liệu chỉ dùng trong một công thức

- Phép _hiệu đối xứng_ (symmetric difference) của `set` là nơi các phần tử xuất hiện trong `<set_1>` hoặc `<set_2>`, nhưng không phải **_cả hai_** tập.
- Phép _hiệu đối xứng_ của `set` cũng giống như lấy phép _hợp_ của `set` trừ đi phép _giao_ của `set`, ví dụ `(<set_1> | <set_2>) - (<set_1> & <set_2>)`.
- Phép _hiệu đối xứng_ của nhiều hơn hai `sets` sẽ bao gồm các phần tử lặp lại nhiều hơn hai lần trên các `sets` đầu vào.
  Để loại bỏ các phần tử lặp lại giữa các tập này, cần trừ đi các phép _giao_ giữa từng cặp `set` khỏi hiệu đối xứng.
- Dùng [concept: loops](/tracks/python/concepts/loops) để lặp qua các món ăn khác nhau có thể hữu ích ở đây.


[hashable]: https://docs.python.org/3.7/glossary.html#term-hashable
[iterable]: https://docs.python.org/3/glossary.html#term-iterable
[sets]: https://docs.python.org/3/tutorial/datastructures.html#sets
