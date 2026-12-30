# Hướng dẫn

Một số hữu tỉ được định nghĩa là thương của hai số nguyên `a` và `b`, lần lượt được gọi là tử số và mẫu số, trong đó `b != 0`.

~~~~exercism/note
Lưu ý rằng về mặt toán học, mẫu số không thể bằng không.
Tuy nhiên, trong nhiều cách triển khai số hữu tỉ, bạn sẽ thấy mẫu số được phép bằng không với hành vi tương tự dương vô cực hoặc âm vô cực trong số dấu phẩy động.
Trong những trường hợp đó, tử số và mẫu số nhìn chung vẫn không thể đồng thời bằng không.
~~~~

Giá trị tuyệt đối `|r|` của số hữu tỉ `r = a/b` bằng `|a|/|b|`.

Tổng của hai số hữu tỉ `r₁ = a₁/b₁` và `r₂ = a₂/b₂` là `r₁ + r₂ = a₁/b₁ + a₂/b₂ = (a₁ * b₂ + a₂ * b₁) / (b₁ * b₂)`.

Hiệu của hai số hữu tỉ `r₁ = a₁/b₁` và `r₂ = a₂/b₂` là `r₁ - r₂ = a₁/b₁ - a₂/b₂ = (a₁ * b₂ - a₂ * b₁) / (b₁ * b₂)`.

Tích (phép nhân) của hai số hữu tỉ `r₁ = a₁/b₁` và `r₂ = a₂/b₂` là `r₁ * r₂ = (a₁ * a₂) / (b₁ * b₂)`.

Phép chia một số hữu tỉ `r₁ = a₁/b₁` cho một số hữu tỉ khác `r₂ = a₂/b₂` là `r₁ / r₂ = (a₁ * b₂) / (a₂ * b₁)` nếu `a₂` khác không.

Luỹ thừa của một số hữu tỉ `r = a/b` với số mũ nguyên không âm `n` là `r^n = (a^n)/(b^n)`.

Luỹ thừa của một số hữu tỉ `r = a/b` với số mũ nguyên âm `n` là `r^n = (b^m)/(a^m)`, trong đó `m = |n|`.

Luỹ thừa của một số hữu tỉ `r = a/b` với một số thực (dấu phẩy động) `x` là thương `(a^x)/(b^x)`, là một số thực.

Luỹ thừa của một số thực `x` với một số hữu tỉ `r = a/b` là `x^(a/b) = root(x^a, b)`, trong đó `root(p, q)` là căn bậc `q` của `p`.

Hãy triển khai các phép toán sau:

- phép cộng, phép trừ, phép nhân và phép chia hai số hữu tỉ,
- giá trị tuyệt đối, luỹ thừa của một số hữu tỉ cho trước với số mũ nguyên, luỹ thừa của một số hữu tỉ cho trước với số mũ thực (dấu phẩy động), luỹ thừa của một số thực với một số hữu tỉ.

Bản triển khai số hữu tỉ của bạn luôn phải được rút gọn về dạng tối giản.
Ví dụ, `4/4` phải rút gọn thành `1/1`, `30/60` phải rút gọn thành `1/2`, `12/8` phải rút gọn thành `3/2`, v.v.
Để rút gọn một số hữu tỉ `r = a/b`, hãy chia `a` và `b` cho ước chung lớn nhất (gcd) của `a` và `b`.
Ví dụ, `gcd(12, 8) = 4`, nên `r = 12/8` có thể rút gọn thành `(12/4)/(8/4) = 3/2`.
Dạng rút gọn của một số hữu tỉ phải ở "dạng chuẩn" (mẫu số luôn phải là số nguyên dương).
Nếu mẫu số là số nguyên âm, hãy nhân cả tử số và mẫu số với `-1` để đảm bảo đạt dạng chuẩn.
Ví dụ, `3/-4` phải được rút gọn thành `-3/4`.

Giả sử ngôn ngữ lập trình bạn đang dùng không có sẵn bản triển khai số hữu tỉ.
