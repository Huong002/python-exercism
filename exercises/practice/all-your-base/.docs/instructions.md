# Hướng dẫn

Chuyển đổi một dãy chữ số biểu diễn một số trong cơ số này sang một dãy chữ số biểu diễn cùng số đó trong một cơ số khác.

~~~~exercism/note
Hãy thử tự triển khai phép chuyển đổi.
Đừng dùng một công cụ khác để thực hiện việc chuyển đổi thay bạn.
~~~~

## Về [Hệ đếm theo vị trí][positional-notation]

Trong hệ đếm theo vị trí, một số ở cơ số **b** có thể được hiểu là tổ hợp tuyến tính các luỹ thừa của **b**.

Số 42, _ở cơ số 10_, có nghĩa là:

`(4 × 10¹) + (2 × 10⁰)`

Số 101010, _ở cơ số 2_, có nghĩa là:

`(1 × 2⁵) + (0 × 2⁴) + (1 × 2³) + (0 × 2²) + (1 × 2¹) + (0 × 2⁰)`

Số 1120, _ở cơ số 3_, có nghĩa là:

`(1 × 3³) + (1 × 3²) + (2 × 3¹) + (0 × 3⁰)`

_Đúng vậy. Ba con số trên hoàn toàn bằng nhau. Chúc mừng bạn!_

[positional-notation]: https://en.wikipedia.org/wiki/Positional_notation
