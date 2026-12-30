# Gợi ý

## Tổng quan

- Vòng lặp [`while`][while-loops] được dùng cho phép lặp _không xác định_ (không đếm trước số lần).
- Vòng lặp [`for`][for-loops] được dùng cho phép lặp _xác định_ (có đếm số lần).
- Các từ khoá [`break` và `continue`][control flow] giúp tuỳ chỉnh hành vi của vòng lặp.
- [`range(<start>, <stop>, <step>)`][range] có thể được dùng để tạo một dãy cho bộ đếm vòng lặp.
- Hàm dựng sẵn [`enumerate()`][enumerate] sẽ trả về các cặp (`<value>`, `<index>`) để lặp qua.

Ngoài ra, việc quen thuộc với những kiến thức sau sẽ giúp bạn hoàn thành các nhiệm vụ:

- [`lists`][list]: indexing, `list` lồng nhau, [`<list>.append()`][append and pop], [`<list>.pop()`][append and pop].
- [`str`][str]: hàm khởi tạo `str()`, dùng `+` để nối chuỗi, hoặc tuỳ chọn [`f-strings`][f-strings].

## 1. Làm tròn điểm số

- Vòng lặp `While` sẽ tiếp tục chạy cho đến khi điều kiện kiểm tra được đánh giá là `False`.
- `<list>.pop()` sẽ xoá và trả về phần tử cuối cùng trong một `list`.
- `list` rỗng được đánh giá là `False` (hầu hết các đối tượng rỗng trong Python đều là "Falsy").

## 2. Học sinh không đạt

- Không cần khai báo bộ đếm `loop` hay bộ đếm `index` khi lặp qua một đối tượng bằng vòng lặp `for`.
- Bạn cần tạo một bộ đếm kết quả và _tăng dần nó_ — rồi `return` số lượng học sinh không đạt khi vòng lặp kết thúc.

## 3. Nhóm điểm "cao nhất"

- Không cần khai báo bộ đếm `loop` hay bộ đếm `index` khi lặp qua một đối tượng bằng vòng lặp `for`.
- Việc tạo một `list` rỗng để thêm các điểm "cao nhất" vào rất hữu ích ở đây.
- `<list>.append()` giúp thêm phần tử vào `list` kết quả.

## 4. Tính thang điểm chữ

- Đây là các _ngưỡng dưới_.
_Ngưỡng dưới_ của điểm "D" là **41**, vì điểm "F" là **<= 40**.
- [`range()`][range] có thể hữu ích để tạo một dãy với các bước tăng phù hợp từ "F" -> "A".
- [`round()`][round] không có tham số sẽ làm tròn các bước tăng rất gọn.
- Tương tự nhiệm vụ "nhóm điểm cao nhất", `<list>.append()` có thể được dùng để thêm các phần tử từ `range()` vào `list` kết quả.

## 5. Ghép tên với điểm số

- [`enumerate()`][enumerate] có thể hữu ích ở đây.
- Nếu cả hai `list` có cùng độ dài và được sắp xếp theo cùng một cách, liệu bạn có thể dùng `index` của `list` này để lấy `value` từ `list` kia không?

## 6. Điểm "tuyệt đối"

- Có thể có hoặc không có học sinh đạt 100 điểm, và bạn không thể trả về `[]` nếu chưa kiểm tra **tất cả** điểm số.
- Các câu lệnh (*statement*) [`control flow`][control flow] như `continue` và `break` có thể hữu ích để bỏ qua các giá trị không mong muốn.

[append and pop]: https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
[control flow]: https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements-and-else-clauses-on-loops
[enumerate]: https://docs.python.org/3/library/functions.html#enumerate
[f-strings]: https://docs.python.org/3/reference/lexical_analysis.html#formatted-string-literals
[for-loops]: https://docs.python.org/3/tutorial/controlflow.html#for-statements
[list]: https://docs.python.org/3/library/stdtypes.html#list
[range]: https://docs.python.org/3/tutorial/controlflow.html#the-range-function
[round]: https://docs.python.org/3/library/functions.html#round
[str]: https://docs.python.org/3/library/stdtypes.html#str
[while-loops]: https://docs.python.org/3/reference/compound_stmts.html#the-while-statement
