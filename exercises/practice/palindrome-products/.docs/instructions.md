# Hướng dẫn

Tìm các tích đối xứng (palindrome products) trong một khoảng cho trước.

Số đối xứng (palindromic number) là số vẫn giữ nguyên giá trị khi đảo ngược các chữ số của nó.
Ví dụ, `121` là số đối xứng nhưng `112` thì không.

Với một khoảng số cho trước, hãy tìm số đối xứng lớn nhất và nhỏ nhất là tích của hai số nằm trong khoảng đó.

Giải pháp của bạn cần trả về số đối xứng lớn nhất và nhỏ nhất, cùng với các thừa số tương ứng của mỗi số trong khoảng đã cho.
Nếu số đối xứng lớn nhất hoặc nhỏ nhất có nhiều hơn một cặp thừa số trong khoảng đó, hãy trả về tất cả các cặp thừa số.

## Ví dụ 1

Với khoảng `[1, 9]` (bao gồm cả hai đầu mút)...

Và danh sách tất cả các tích có thể có trong khoảng này:
`[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16, 18, 15, 21, 24, 27, 20, 28, 32, 36, 25, 30, 35, 40, 45, 42, 48, 54, 49, 56, 63, 64, 72, 81]`

Các tích đối xứng trong trường hợp này là tất cả các số có một chữ số:
`[1, 2, 3, 4, 5, 6, 7, 8, 9]`

Tích đối xứng nhỏ nhất là `1`.
Các thừa số của nó là `(1, 1)`.
Tích đối xứng lớn nhất là `9`.
Các thừa số của nó là `(1, 9)` và `(3, 3)`.

## Ví dụ 2

Với khoảng `[10, 99]` (bao gồm cả hai đầu mút)...

Tích đối xứng nhỏ nhất là `121`.
Các thừa số của nó là `(11, 11)`.
Tích đối xứng lớn nhất là `9009`.
Các thừa số của nó là `(91, 99)`.
