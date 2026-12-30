# Hướng dẫn

Triển khai mã hoá và giải mã đại lượng độ dài biến đổi (variable length quantity).

Mục tiêu của bài tập này là triển khai mã hoá/giải mã [VLQ][vlq].

Nói ngắn gọn, mục tiêu của phép mã hoá này là mã hoá các giá trị số nguyên theo cách tiết kiệm byte.
Chỉ 7 bit đầu tiên của mỗi byte là có ý nghĩa (căn phải; tương tự như một byte ASCII).
Vì vậy, nếu bạn có một giá trị 32-bit, bạn phải tách nó thành một chuỗi các byte 7-bit.
Tất nhiên, bạn sẽ có số lượng byte thay đổi tuỳ thuộc vào số nguyên của bạn.
Để chỉ ra byte nào là byte cuối cùng của chuỗi, bạn để bit #7 bằng 0.
Ở tất cả các byte đứng trước, bạn đặt bit #7 bằng 1.

Vì vậy, nếu một số nguyên nằm trong khoảng `0-127`, nó có thể được biểu diễn bằng một byte.
Mặc dù VLQ có thể xử lý các số có kích thước tuỳ ý, trong bài tập này chúng ta sẽ chỉ giới hạn ở những số vừa trong một số nguyên không dấu 32-bit.
Dưới đây là các ví dụ về số nguyên dưới dạng giá trị 32-bit và đại lượng độ dài biến đổi tương ứng:

```text
 NUMBER        VARIABLE QUANTITY
00000000              00
00000040              40
0000007F              7F
00000080             81 00
00002000             C0 00
00003FFF             FF 7F
00004000           81 80 00
00100000           C0 80 00
001FFFFF           FF FF 7F
00200000          81 80 80 00
08000000          C0 80 80 00
0FFFFFFF          FF FF FF 7F
```

[vlq]: https://en.wikipedia.org/wiki/Variable-length_quantity
