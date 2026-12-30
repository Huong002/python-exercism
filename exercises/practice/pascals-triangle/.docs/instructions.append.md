# Hướng dẫn bổ sung

## Cách bài tập này được triển khai trong Python: Đệ quy

Bài tập này được thiết kế để hoàn thành bằng [concept:python/recursion](), thay vì dùng vòng lặp.
Một hàm đệ quy (*recursion*) là hàm tự gọi chính nó, rất hữu ích khi giải các bài toán được định nghĩa dựa trên chính chúng.
Để tránh đệ quy vô hạn (hay cụ thể hơn là tránh làm tràn `stack`), người ta sử dụng thứ gọi là "base case" (trường hợp cơ sở).
Khi đạt đến base case, một giá trị không đệ quy sẽ được trả về, cho phép lời gọi hàm trước đó hoàn tất và trả về giá trị của nó, cứ thế lan ngược xuống `stack` cho đến khi lời gọi hàm đầu tiên trả về đáp án.
Chúng ta có thể viết một hàm đệ quy để tìm giá trị của 5! (tức là 5 * 4 * 3 * 2 * 1) như sau:

````python
def factorial(number):
  if number <= 1:  # base case
    return 1

  return number * factorial(number - 1) # recursive case

print(factorial(5)) # returns 120
````

Cuối cùng, cần lưu ý rằng Python giới hạn số lần gọi đệ quy có thể thực hiện (mặc định là 1000) và không tối ưu hoá cho [đệ quy đuôi][tail-recursion].

## Thông báo ngoại lệ

Đôi khi bạn cần [kích hoạt một ngoại lệ][raising] (*exception*).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ ra nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ đáng kể khi debug.
Với những tình huống bạn biết rõ nguyên nhân lỗi thuộc một kiểu cụ thể, bạn có thể chọn `raise` một trong các [kiểu lỗi tích hợp sẵn][built-in-errors], nhưng vẫn nên kèm theo thông báo có ý nghĩa.

Bài tập cụ thể này yêu cầu bạn dùng [câu lệnh raise][raise-statement] (*statement*) để "ném" nhiều `ValueErrors` nếu hàm `rows()` được truyền vào một số âm.
Các bài kiểm thử sẽ chỉ đạt nếu bạn vừa `raise` `exception` vừa kèm theo một thông báo lỗi.

Để `raise` một `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# if the rows function is passed a negative number.
raise ValueError("number of rows is negative")
```

[built-in-errors]: https://docs.python.org/3/library/exceptions.html#base-classes
[raise-statement]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
[raising]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
[tail-recursion]: https://www.geeksforgeeks.org/tail-recursion/