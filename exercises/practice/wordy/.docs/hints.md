# Gợi ý

## Tổng quát

- Thử thách này xoay quanh việc kiểm tra hợp lệ, "làm sạch" và xử lý câu hỏi được đưa vào theo **_đúng thứ tự_**.
- Nếu đọc kỹ hướng dẫn và các bài kiểm thử, bạn sẽ thấy có ba điều kiện cần thoả mãn để một câu hỏi là "hợp lệ".
Nếu câu hỏi không hợp lệ, bạn sẽ cần [phát sinh][raise-statement] một [ValueError][value-error] kèm thông báo (_`ValueError("unknown operation")`_).
  Tốt nhất là bạn nên hoàn tất bước kiểm tra này trước khi làm bất kỳ việc gì khác.
- Việc xử lý câu hỏi trước khi tính đáp án chủ yếu dựa vào việc tận dụng các [phương thức chuỗi][str-methods].
Một vài phương thức phổ biến nên tìm hiểu gồm `str.removeprefix`, `str.removesuffix`, `str.replace` và `str.strip`.
Những phương thức/toán tử khác bạn có thể muốn xem qua là `str.startswith`, `str.endswith` và `in` (_có thể áp dụng cho nhiều kiểu hơn là chỉ chuỗi_).

- Bạn có thể lặp qua một chuỗi.
Tuy nhiên, sẽ **dễ hơn nhiều** nếu lặp qua một danh sách các _từ_ khi chuỗi cần xử lý là một câu hoặc đoạn văn có khoảng trắng.
[`str.split`][split] có thể tách chuỗi và trả về một danh sách các "từ".
- Một vòng lặp [`while-loop`][while-loop] rất hữu ích để lặp qua câu hỏi nhằm xử lý từng phần tử.
- Để giảm bớt các bước kiểm tra lỗi và xử lý lỗi gọn gàng hơn, nên dùng [`try-except`][handling-exceptions] khi xử lý câu hỏi.
- **Lưu ý**: câu hỏi được xử lý **_từ trái sang phải_**.
Điều đó có nghĩa là "1 plus 12 minus 3 multiplied by 4" sẽ được xử lý bằng cách:
  - Tính "1 plus 12" (13),
  - Tính "13 minus 3" (10),
  - Tính "10 multiplied by 4" (40).
  - Kết quả của phép tính đầu tiên được _ghép với phần còn lại của câu hỏi để tạo thành câu hỏi mới cho bước tiếp theo_.
    - Kỹ thuật này đôi khi được gọi là [mẫu tích luỹ][accumulator-pattern] (*accumulator pattern*), hoặc [fold][fold] / [foldl][foldl] trong các ngôn ngữ lập trình hàm như [Haskell][haskell-folds] hay Lisp.
    - Python có hai công cụ được thiết kế sẵn để áp dụng `accumulator-pattern` cho các cấu trúc dữ liệu khả lặp (*iterable*) như `lists`, `tuples` và `strings`.
      [`functools.reduce`][reduce] và [`itertools.accumulate`][accumulate] có thể rất thú vị để tìm hiểu ở đây.

- Bài tập này có nhiều cách giải tiềm năng và nhiều hướng tiếp cận khác nhau.
Không có hướng nào rõ ràng là "tốt hơn" hướng khác, mặc dù một hướng cụ thể có thể thú vị hơn hoặc phù hợp hơn với điều bạn muốn học hay khám phá lúc này.


[accumulate]: https://docs.python.org/3/library/itertools.html#itertools.accumulate
[accumulator-pattern]: https://muzny.github.io/csci1200-notes/08/2/accumulator.html
[fold]: https://en.wikipedia.org/wiki/Fold_(higher-order_function)
[foldl]: https://slim.computer/eecs-111-ta-guide/material/higher-order/Fold.html
[handling-exceptions]: https://docs.python.org/3.11/tutorial/errors.html#handling-exceptions
[haskell-folds]: https://www.ashwinnarayan.com/post/a-study-on-haskell-folds/
[raise-statement]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
[reduce]: https://docs.python.org/3/library/functools.html#functools.reduce
[split]: https://docs.python.org/3.9/library/stdtypes.html#str.split
[str-methods]: https://docs.python.org/3/library/stdtypes.html#string-methods
[value-error]: https://docs.python.org/3.11/library/exceptions.html#ValueError
[while-loop]: https://python-practice.com/learn/loops/while_loop/
