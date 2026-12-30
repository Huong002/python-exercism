# Gợi ý

## Tổng quan

- [Tuple][tuples] là các [kiểu dãy (*sequence types*)][sequence types] bất biến (*immutable*) có thể chứa bất kỳ kiểu dữ liệu nào.
- Tuple là đối tượng [khả lặp (*iterable*)][iterable].
Nếu bạn cần cả chỉ số lẫn giá trị, hãy dùng [`enumerate()`][enumerate].
- Các phần tử bên trong tuple có thể được truy cập qua [ký pháp ngoặc vuông (*bracket notation*)][bracket notation], dùng chỉ số bắt đầu từ 0 tính từ bên trái, hoặc -1 tính từ bên phải.
Bạn cũng có thể dùng các [thao tác dãy thông dụng (*Common Sequence Operations*)][common sequence operations] khác khi làm việc với tuple.

## 1. Trích xuất toạ độ

- Hãy nhớ: tuple cho phép truy cập qua *chỉ số*, bằng *dấu ngoặc vuông*.
Chỉ số bắt đầu từ 0 tính từ bên trái.

## 2. Định dạng toạ độ

- Xem [`class tuple`][class tuple] để biết thêm chi tiết về tuple.
- Xem [`class str`][class str] để biết thêm chi tiết về chuỗi.

## 3. So khớp toạ độ

- Bạn có thể dùng những phương thức nào ở đây để [kiểm tra sự tồn tại (*testing membership*)][testing membership]?
- Xem [`class tuple`][class tuple] để biết thêm chi tiết về tuple.
- Bạn có thể tái sử dụng hàm `convert_coordinate()` của mình không?

## 4. Kết hợp các bản ghi trùng khớp

- Hãy nhớ rằng tuple hỗ trợ tất cả các [thao tác dãy thông dụng][common sequence operations].
- Bạn có thể tái sử dụng hàm `compare_records()` của mình ở đây không?

## 5. "Dọn dẹp" và tạo báo cáo cho tất cả bản ghi

- Hãy nhớ: tuple là *bất biến*, nhưng nội dung bên trong vẫn có thể truy cập qua *chỉ số* bằng *ký pháp ngoặc vuông*.
- Tuple không bắt buộc phải dùng dấu ngoặc đơn trừ khi có sự *mơ hồ*.
- Python có nhiều cách định dạng chuỗi.
[`str.format()`][str.format] và [`f-strings`][f-strings] là hai cách rất phổ biến.
- Có nhiều tuỳ chọn định dạng văn bản khả dụng thông qua [`format specification mini-language`][format specification mini-language] của Python.

[bracket notation]: https://stackoverflow.com/questions/30250282/whats-the-difference-between-the-square-bracket-and-dot-notations-in-python
[class str]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[class tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[enumerate]: https://docs.python.org/3/library/functions.html#enumerate
[f-strings]: https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals
[format specification mini-language]: https://docs.python.org/3/library/string.html#format-specification-mini-language
[iterable]: https://docs.python.org/3/glossary.html#term-iterable
[sequence types]: https://docs.python.org/3/library/stdtypes.html#typesseq
[str.format]: https://docs.python.org/3/library/stdtypes.html#str.format
[testing membership]: https://docs.python.org/3/reference/expressions.html#membership-test-operations
[tuples]: https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences
