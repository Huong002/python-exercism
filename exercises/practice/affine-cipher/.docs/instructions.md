# Hướng dẫn

Hãy triển khai mật mã affine (affine cipher), một hệ thống mã hoá cổ đại được tạo ra ở Trung Đông.

Mật mã affine là một loại mật mã thay thế đơn bảng chữ cái.
Mỗi ký tự được ánh xạ sang giá trị số tương ứng, được mã hoá bằng một hàm toán học, rồi chuyển lại thành chữ cái ứng với giá trị số mới.

## Mã hoá

Hàm mã hoá là:

```text
E(x) = (ax + b) mod m
```

Trong đó:

- `x` là chỉ số của chữ cái từ `0` đến độ dài bảng chữ cái trừ 1.
- `m` là độ dài bảng chữ cái.
  Với bảng chữ cái Latin, `m` là `26`.
- `a` và `b` là các số nguyên tạo thành khoá mã hoá.

Hai giá trị `a` và `m` phải _nguyên tố cùng nhau_ (_coprime_ hay _relatively prime_) để việc giải mã tự động thành công, tức là ước chung duy nhất của chúng là `1` (bạn có thể xem thêm thông tin trong [bài viết Wikipedia về số nguyên tố cùng nhau][coprime-integers]).
Trong trường hợp `a` không nguyên tố cùng nhau với `m`, chương trình của bạn cần báo lỗi.
Ngược lại, nó phải mã hoá hoặc giải mã bằng khoá được cung cấp.

Trong phạm vi bài tập này, chữ số là đầu vào hợp lệ nhưng không được mã hoá.
Khoảng trắng và dấu câu được loại bỏ.
Bản mã được viết thành các nhóm có độ dài cố định phân cách bởi dấu cách, với kích thước nhóm truyền thống là `5` chữ cái.
Điều này nhằm làm cho việc đoán văn bản đã mã hoá dựa trên ranh giới từ trở nên khó hơn.

## Giải mã

Hàm giải mã là:

```text
D(y) = (a^-1)(y - b) mod m
```

Trong đó:

- `y` là giá trị số của một chữ cái đã mã hoá, tức là `y = E(x)`
- cần lưu ý rằng `a^-1` là nghịch đảo nhân modulo (modular multiplicative inverse - MMI) của `a mod m`
- nghịch đảo nhân modulo chỉ tồn tại nếu `a` và `m` nguyên tố cùng nhau.

MMI của `a` là `x` sao cho phần dư khi chia `ax` cho `m` bằng `1`:

```text
ax mod m = 1
```

Bạn có thể tìm thêm thông tin về cách tìm Nghịch đảo nhân modulo và ý nghĩa của nó trong [bài viết Wikipedia liên quan][mmi].

## Ví dụ chung

- Mã hoá `"test"` cho ra `"ybty"` với khoá `a = 5`, `b = 7`
- Giải mã `"ybty"` cho ra `"test"` với khoá `a = 5`, `b = 7`
- Giải mã `"ybty"` cho ra `"lqul"` với khoá sai `a = 11`, `b = 7`
- Giải mã `"kqlfd jzvgy tpaet icdhm rtwly kqlon ubstx"` cho ra `"thequickbrownfoxjumpsoverthelazydog"` với khoá `a = 19`, `b = 13`
- Mã hoá `"test"` với khoá `a = 18`, `b = 13` là một lỗi vì `18` và `26` không nguyên tố cùng nhau

## Ví dụ tìm Nghịch đảo nhân modulo (MMI)

Tìm MMI cho `a = 15`:

- `(15 * x) mod 26 = 1`
- `(15 * 7) mod 26 = 1`, tức là `105 mod 26 = 1`
- `7` là MMI của `15 mod 26`

[mmi]: https://en.wikipedia.org/wiki/Modular_multiplicative_inverse
[coprime-integers]: https://en.wikipedia.org/wiki/Coprime_integers
