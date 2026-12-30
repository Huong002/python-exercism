# Gợi ý

## Tổng quan

- Tài liệu Python về [Control Flow Tools][control flow tools] và hướng dẫn của Real Python về [conditionals][real python conditionals] là những nơi rất tốt để bắt đầu.
- Tài liệu Python về [Boolean Operations][boolean operations] giúp ôn lại `bools` rất hiệu quả, cũng như hướng dẫn của Real Python về [booleans][python booleans].
- Tài liệu Python về [Comparisons][comparisons] và [ví dụ về phép so sánh][python comparisons examples] là tài liệu ôn tập tốt cho các phép so sánh.

## 1. Kiểm tra tính tới hạn

- Toán tử so sánh ([so sánh][comparisons review]) và các phép toán boolean ([concept:python/bools]()) có thể kết hợp và dùng cùng câu lệnh điều kiện (*conditional*).
- Biểu thức (*expression*) điều kiện phải đánh giá thành `True` hoặc `False`.
- `else` có thể dùng cho một khối mã sẽ thực thi khi mọi phép kiểm tra điều kiện đều trả về `False`.

  ```python
     >>> item = 'blue'
     >>> item_2 = 'green'
     
     >>>  if len(item) >= 3 and len(item_2) < 5:
            print('Both pass the test!')
          elif len(item) >= 3 or len(item_2) < 5:
            print('One passes the test!')
          else:
            print('None pass the test!')
    ...
    One passes the test!
  ```

## 2. Xác định dải công suất đầu ra

- Toán tử so sánh có thể kết hợp và dùng cùng câu lệnh điều kiện.
- Có thể dùng bất kỳ số lượng câu lệnh (*statement*) `elif` nào làm các "nhánh" quyết định.
- Mỗi "nhánh" có thể có một `return` riêng, dù điều này đôi khi bị các công cụ linter coi là "không chuẩn lắm".
- Nếu linter cảnh báo, bạn có thể gán kết quả của mỗi nhánh vào một biến chung rồi `return` biến đó.

## 3. Cơ chế an toàn dự phòng

- Toán tử so sánh có thể kết hợp và dùng cùng câu lệnh điều kiện.
- Có thể dùng bất kỳ số lượng câu lệnh `elif` nào làm các "nhánh" quyết định.
- Mỗi "nhánh" có thể có một `return` riêng, dù điều này đôi khi bị các công cụ linter coi là "không chuẩn lắm".
- Nếu linter cảnh báo, bạn có thể gán kết quả của mỗi nhánh vào một biến chung rồi `return` biến đó.

[boolean operations]: https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not
[comparisons review]: https://www.learnpython.dev/02-introduction-to-python/090-boolean-logic/20-comparisons/
[comparisons]: https://docs.python.org/3/library/stdtypes.html#comparisons
[control flow tools]: https://docs.python.org/3/tutorial/controlflow.html
[python booleans]: https://realpython.com/python-boolean/
[python comparisons examples]: https://www.tutorialspoint.com/python/comparison_operators_example.htm
[real python conditionals]: https://realpython.com/python-conditional-statements/
