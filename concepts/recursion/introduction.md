# Giới thiệu

Đệ quy (*recursion*) là cách lặp lại mã trong một hàm bằng việc chính hàm đó tự gọi lại chính nó.
Có thể xem nó như một cách khác để tạo vòng lặp hoặc duyệt lặp.
Giống như vòng lặp, một biểu thức (*expression*) Boolean hoặc phép kiểm tra `True`/`False` được dùng để xác định khi nào cần dừng thực thi đệ quy.
_Khác với_ vòng lặp, đệ quy không có điều kiện dừng trong Python không thể chạy vô hạn.
Các giá trị được dùng trong mỗi lần gọi hàm đều được đặt vào một [frame][stack-frame] riêng trên [stack của trình thông dịch (*interpreter*)][what-is-the-call-stack] Python.
Nếu tổng số lần gọi hàm chiếm nhiều dung lượng hơn phần bộ nhớ mà stack còn trống, chương trình sẽ gặp lỗi.

```python
def print_increment(step, max_value):
    if step > max_value:
        return
    print(f'The step is {step}')
    print_increment(step + 1, max_value)


def main():
    print_increment(1, 2)
    print("After recursion")

if __name__ == "__main__":
    main()

```

Đoạn mã này sẽ in ra

```
The step is 1
The step is 2
After recursion
```

Trong một số tình huống, cách biểu diễn bằng đệ quy có thể dễ đọc hơn và/hoặc dễ suy luận hơn so với cách dùng vòng lặp.


[stack-frame]: https://shanechang.com/p/python-frames-systems-programming-connection/
[what-is-the-call-stack]: https://en.wikipedia.org/wiki/Call_stack
