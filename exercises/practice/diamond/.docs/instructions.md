# Hướng dẫn

Bài toán diamond kata nhận đầu vào là một chữ cái và xuất ra hình kim cương (hình thoi).
Cho một chữ cái, nó sẽ in ra một hình kim cương bắt đầu bằng 'A', với chữ cái được cung cấp nằm ở điểm rộng nhất.

## Yêu cầu

- Hàng đầu tiên chứa một chữ 'A'.
- Hàng cuối cùng chứa một chữ 'A'.
- Tất cả các hàng, ngoại trừ hàng đầu tiên và hàng cuối cùng, có đúng hai chữ cái giống hệt nhau.
- Tất cả các hàng có số khoảng trắng ở cuối bằng số khoảng trắng ở đầu. (Con số này có thể là 0).
- Hình kim cương đối xứng theo chiều ngang.
- Hình kim cương đối xứng theo chiều dọc.
- Hình kim cương có dạng hình vuông (chiều rộng bằng chiều cao).
- Các chữ cái tạo thành hình kim cương.
- Nửa trên có các chữ cái theo thứ tự tăng dần.
- Nửa dưới có các chữ cái theo thứ tự giảm dần.
- Bốn góc (chứa các khoảng trắng) là các hình tam giác.

## Ví dụ

Trong các ví dụ sau, khoảng trắng được biểu thị bằng ký tự `·`.

Hình kim cương cho chữ cái 'A':

```text
A
```

Hình kim cương cho chữ cái 'C':

```text
··A··
·B·B·
C···C
·B·B·
··A··
```

Hình kim cương cho chữ cái 'E':

```text
····A····
···B·B···
··C···C··
·D·····D·
E·······E
·D·····D·
··C···C··
···B·B···
····A····
```
