# Hướng dẫn

[Quy trình xác thực ISBN-10][isbn-verification] được dùng để kiểm tra tính hợp lệ của mã số định danh sách.
Những mã này thường chứa dấu gạch nối và có dạng như: `3-598-21508-8`

## ISBN

Định dạng ISBN-10 gồm 9 chữ số (từ 0 đến 9) cộng thêm một ký tự kiểm tra (chỉ có thể là một chữ số hoặc chữ X).
Trong trường hợp ký tự kiểm tra là X, ký tự này đại diện cho giá trị '10'.
Mã ISBN có thể được truyền kèm hoặc không kèm dấu gạch nối, và có thể kiểm tra tính hợp lệ bằng công thức sau:

```text
(d₁ * 10 + d₂ * 9 + d₃ * 8 + d₄ * 7 + d₅ * 6 + d₆ * 5 + d₇ * 4 + d₈ * 3 + d₉ * 2 + d₁₀ * 1) mod 11 == 0
```

Nếu kết quả bằng 0 thì đó là một mã ISBN-10 hợp lệ, ngược lại thì không hợp lệ.

## Ví dụ

Hãy lấy mã ISBN-10 `3-598-21508-8`.
Chúng ta thay vào công thức và thu được:

```text
(3 * 10 + 5 * 9 + 9 * 8 + 8 * 7 + 2 * 6 + 1 * 5 + 5 * 4 + 0 * 3 + 8 * 2 + 8 * 1) mod 11 == 0
```

Vì kết quả bằng 0, điều này chứng minh mã ISBN của chúng ta hợp lệ.

## Nhiệm vụ

Cho một chuỗi, chương trình cần kiểm tra xem chuỗi được cung cấp có phải là một mã ISBN-10 hợp lệ hay không.
Để thực hiện điều này, bạn cần suy nghĩ về cách tiền xử lý / phân tích chuỗi trước khi tính chữ số kiểm tra cho ISBN.

Chương trình cần có khả năng xác thực ISBN-10 cả khi có lẫn khi không có dấu gạch nối phân cách.

## Lưu ý

Việc chuyển đổi từ chuỗi sang số có thể gặp rắc rối ở một số ngôn ngữ.
Ở đây việc này còn khó hơn một chút vì chữ số kiểm tra của ISBN-10 có thể là 'X' (đại diện cho '10').
Chẳng hạn, `3-598-21507-X` là một mã ISBN-10 hợp lệ.

[isbn-verification]: https://en.wikipedia.org/wiki/International_Standard_Book_Number
