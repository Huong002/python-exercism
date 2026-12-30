# Hướng dẫn

Xác định xem một tam giác là tam giác đều, tam giác cân hay tam giác thường.

Một tam giác _đều_ có cả ba cạnh bằng nhau.

Một tam giác _cân_ có ít nhất hai cạnh bằng nhau.
(Đôi khi người ta định nghĩa là có đúng hai cạnh bằng nhau, nhưng trong phạm vi bài tập này chúng ta sẽ quy ước là ít nhất hai.)

Một tam giác _thường_ có tất cả các cạnh đều có độ dài khác nhau.

## Lưu ý

Để một hình thực sự là tam giác, tất cả các cạnh đều phải có độ dài > 0, và tổng độ dài của bất kỳ hai cạnh nào cũng phải lớn hơn hoặc bằng độ dài của cạnh thứ ba.

~~~~exercism/note
_Tam giác suy biến_ là tam giác có tổng độ dài hai cạnh **bằng** độ dài cạnh thứ ba, ví dụ `1, 1, 2`.
Chúng tôi đã chọn không đưa các bài kiểm thử cho tam giác suy biến vào bài tập này.
Bạn có thể xử lý các tình huống đó nếu muốn, hoặc bỏ qua chúng một cách an toàn.
~~~~

Dưới dạng phương trình:

Gọi `a`, `b`, và `c` là các cạnh của tam giác.
Khi đó, cả ba biểu thức (*expression*) sau phải đúng:

```text
a + b ≥ c
b + c ≥ a
a + c ≥ b
```

Xem thêm [Bất đẳng thức tam giác][triangle-inequality]

[triangle-inequality]: https://en.wikipedia.org/wiki/Triangle_inequality
