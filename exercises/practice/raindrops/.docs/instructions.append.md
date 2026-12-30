# Instructions append

## Cách cấu trúc bài tập này trong Python

Bài tập này được giải tốt nhất bằng toán tử `%` ([modulo][modulo]) của Python, vốn trả về phần dư của phép chia số nguyên dương.
Nó có một method tương đương là `operator.mod()` trong [module `operator`][operator-mod].


Python cũng cung cấp các method tính 'phần dư' bổ sung trong [module `math`][math-module].
[`math.fmod()`][fmod] hoạt động giống `%`, nhưng áp dụng trên số thực (float).
[`math.remainder()`][remainder] triển khai thuật toán "bước gần nhất về 0" cho phần dư của phép chia.
Mặc dù chúng tôi khuyến khích bạn làm quen với các method này, nhưng không method nào trong số chúng cho kết quả khớp chính xác với `%`, và không được khuyến nghị sử dụng cho bài tập này.

Hàm tích hợp sẵn [`divmod()`][divmod] cũng sẽ trả về phần dư khớp với `%` nếu được dùng với hai số nguyên dương, nhưng lại trả về một `tuple` cần phải unpacking.

[divmod]: https://docs.python.org/3/library/functions.html#divmod
[fmod]: https://docs.python.org/3/library/math.html#math.fmod
[math-module]: https://docs.python.org/3/library/math.html
[modulo]: https://www.programiz.com/python-programming/operators#arithmetic
[operator-mod]: https://docs.python.org/3/library/operator.html#operator.mod
[remainder]: https://docs.python.org/3/library/math.html#math.remainder
