# Hướng dẫn

Nhiệm vụ của bạn là giúp triển khai:

- bộ phát, có nhiệm vụ tính toán chuỗi truyền tải, và
- bộ thu, có nhiệm vụ giải mã chuỗi đó.

Bit chẵn lẻ (*parity bit*) là một cách đơn giản để phát hiện lỗi truyền tải.
Các bộ phát và bộ thu chỉ có thể truyền và nhận _chính xác_ tám bit mỗi lần (bao gồm cả bit chẵn lẻ).
Bit chẵn lẻ được đặt sao cho có một số _chẵn_ các bit 1 trong mỗi lần truyền, và bit chẵn lẻ luôn là bit đầu tiên tính từ bên phải.
Vì vậy, nếu bộ thu nhận được `11000001`, `01110101` hoặc `01000000` (tức là một lần truyền có số lượng bit 1 lẻ), nó biết rằng đã xảy ra lỗi.

Tuy nhiên, thông điệp hiếm khi ngắn như vậy và cần được truyền theo chuỗi khi dài hơn.

Ví dụ, hãy xét thông điệp `11000000 00000001 11000000 11011110` (hoặc `C0 01 C0 DE` ở hệ thập lục phân).

Vì mỗi lần truyền chứa chính xác tám bit, nó chỉ có thể chứa bảy bit dữ liệu và một bit chẵn lẻ.
Do đó, một bit chẵn lẻ phải được chèn vào sau mỗi bảy bit dữ liệu:

```text
11000000 00000001 11000000 11011110
      ↑       ↑       ↑       ↑          (7th bits)
```

Chuỗi truyền tải cho thông điệp này trông như sau:

```text
1100000_ 0000000_ 0111000_ 0001101_ 1110
       ↑        ↑        ↑        ↑      (parity bits)
```

Dữ liệu trong lần truyền đầu tiên của chuỗi (`1100000`) có hai bit 1 (một số chẵn), nên bit chẵn lẻ là 0.
Lần truyền đầu tiên trở thành `11000000` (hoặc `C0` ở hệ thập lục phân).

Dữ liệu trong lần truyền tiếp theo (`0000000`) có không bit 1 (lại là một số chẵn), nên bit chẵn lẻ tiếp tục là 0.
Do đó, lần truyền thứ hai trở thành `00000000` (hoặc `00` ở hệ thập lục phân).

Dữ liệu cho hai lần truyền tiếp theo (`0111000` và `0001101`) có ba bit 1.
Bit chẵn lẻ của chúng được đặt thành 1 để mỗi lần truyền có số lượng bit 1 chẵn.
Chúng được truyền dưới dạng `01110001` và `00011011` (hoặc `71` và `1B` ở hệ thập lục phân).

Lần truyền cuối cùng (`1110`) chỉ có bốn bit dữ liệu.
Vì mỗi lần truyền phải đủ tám bit và bit chẵn lẻ là bit ngoài cùng bên phải, ba bit 0 và sau đó là bit chẵn lẻ sẽ được thêm vào để tạo thành tám bit.
Giờ nó trông như thế này (trong đó `_` là bit chẵn lẻ):

```text
1110 000_
     ↑↑↑   (added 0 bits)
```

Số lượng bit 1 lại là số lẻ, nên bit chẵn lẻ là 1.
Lần truyền cuối cùng trong chuỗi trở thành `11100001` (hoặc `E1` ở hệ thập lục phân).

Toàn bộ chuỗi truyền tải cho thông điệp này là `11000000 00000000 01110001 00011011 11100001` (hoặc `C0 00 71 1B E1` ở hệ thập lục phân).
