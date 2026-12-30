# Giới thiệu

Python có hai cấu trúc vòng lặp.
Vòng lặp `while` dùng cho phép lặp *không xác định* (không đếm trước) và vòng lặp `for` dùng cho phép lặp *xác định* (có đếm trước).
Các từ khoá `break`, `continue`, và `else` giúp tuỳ chỉnh hành vi của vòng lặp.
Các hàm `range(<length of sequence>)` và `enumerate(<iterable>)` hỗ trợ đếm vòng lặp và đánh chỉ mục.

Vòng lặp `while` không chỉ định trước số lần lặp cần thực thi, và sẽ tiếp tục chạy chừng nào biểu thức (*expression*) `loop` hoặc điều kiện kiểm tra còn được tính là `True`.
Vòng lặp sẽ kết thúc khi biểu thức điều kiện được tính là `False`.

```python
while expression:
    set_of_statements
```

Vòng lặp `for` duyệt lần lượt qua các giá trị của bất kỳ dãy nào, và kết thúc khi không còn giá trị nào được trả về.
Hàm `range(<length of sequence>)` cung cấp bộ đếm `loop` hoặc dãy giá trị khi không có cấu trúc dữ liệu hay đối tượng khả lặp (*iterable*) nào khác để duyệt.

```python
# Python will keep track of the loop count internally.
for item in sequence:
    set_of_statements
    
# `range()` is used as an explicit loop counter.  
# This will loop 12 times, from index 0 to index 11.
for item in range(12):
    set_of_statements
```
