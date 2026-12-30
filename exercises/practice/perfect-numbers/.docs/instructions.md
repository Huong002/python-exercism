# Hướng dẫn

Hãy xác định xem một số là số hoàn thiện, số dư hay số thiếu dựa trên hệ thống phân loại số nguyên dương của Nicomachus (60 - 120 CN).

Nhà toán học Hy Lạp [Nicomachus][nicomachus] đã nghĩ ra một hệ thống phân loại cho các số nguyên dương, xếp mỗi số vào duy nhất một trong các nhóm [số hoàn thiện](#perfect), [số dư](#abundant), hoặc [số thiếu](#deficient) dựa trên [tổng ước thực sự][aliquot-sum] của chúng.
_Tổng ước thực sự_ được định nghĩa là tổng tất cả các ước của một số không kể chính nó.
Ví dụ, tổng ước thực sự của `15` là `1 + 3 + 5 = 9`.

<a id="perfect"></a>
## Số hoàn thiện

Một số là số hoàn thiện khi nó bằng tổng ước thực sự của chính nó.
Ví dụ:

- `6` là số hoàn thiện vì `1 + 2 + 3 = 6`
- `28` là số hoàn thiện vì `1 + 2 + 4 + 7 + 14 = 28`

<a id="abundant"></a>
## Số dư

Một số là số dư khi nó nhỏ hơn tổng ước thực sự của chính nó.
Ví dụ:

- `12` là số dư vì `1 + 2 + 3 + 4 + 6 = 16`
- `24` là số dư vì `1 + 2 + 3 + 4 + 6 + 8 + 12 = 36`

<a id="deficient"></a>
## Số thiếu

Một số là số thiếu khi nó lớn hơn tổng ước thực sự của chính nó.
Ví dụ:

- `8` là số thiếu vì `1 + 2 + 4 = 7`
- Các số nguyên tố đều là số thiếu

## Nhiệm vụ

Hãy cài đặt cách để xác định xem một số cho trước có phải là [số hoàn thiện](#perfect) hay không.
Tuỳ thuộc vào lộ trình ngôn ngữ của bạn, bạn cũng có thể cần cài đặt cách để xác định xem một số cho trước là [số dư](#abundant) hay [số thiếu](#deficient).

[nicomachus]: https://en.wikipedia.org/wiki/Nicomachus
[aliquot-sum]: https://en.wikipedia.org/wiki/Aliquot_sum