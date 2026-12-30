<a id="introduction"></a>
# Giới thiệu

Ngày nay, hầu hết mọi người trên thế giới sử dụng chữ số Ả Rập (0–9).
Nhưng nếu quay ngược lại hai nghìn năm trước, bạn sẽ thấy phần lớn người châu Âu lại dùng chữ số La Mã.

Để viết một số La Mã, chúng ta sử dụng các chữ cái Latin sau, mỗi chữ cái có một giá trị:

| M    | D   | C   | L   | X   | V   | I   |
| ---- | --- | --- | --- | --- | --- | --- |
| 1000 | 500 | 100 | 50  | 10  | 5   | 1   |

Một số La Mã là một chuỗi các chữ cái này, và giá trị của nó bằng tổng giá trị của các chữ cái.
Ví dụ, `XVIII` có giá trị là 18 (`10 + 5 + 1 + 1 + 1 = 18`).

Tuy nhiên, có một quy tắc khiến mọi thứ phức tạp hơn: **không được dùng cùng một chữ cái quá ba lần liên tiếp**.
Điều đó có nghĩa là chúng ta không thể biểu diễn những số như 4 bằng cách viết tưởng chừng tự nhiên là `IIII`.
Thay vào đó, với các số này, chúng ta dùng phương pháp trừ giữa hai chữ cái.
Vì vậy, ta xem `4` không phải là `1 + 1 + 1 + 1` mà là `5 - 1`.
Và hơi ngược với tư duy hiện đại một chút, chúng ta viết số nhỏ hơn ở phía trước.
Quy tắc này chỉ áp dụng cho các trường hợp sau: 4 (`IV`), 9 (`IX`), 40 (`XL`), 90 (`XC`), 400 (`CD`) và 900 (`CM`).

Thứ tự rất quan trọng trong chữ số La Mã!
Các chữ cái (và các tổ hợp đặc biệt ở trên) phải được sắp xếp theo giá trị giảm dần từ trái sang phải.

Dưới đây là một số ví dụ:

```text
 105 => CV
---- => --
 100 => C
+  5 =>  V
```

```text
 106 => CVI
---- => --
 100 => C
+  5 =>  V
+  1 =>   I
```

```text
 104 => CIV
---- => ---
 100 => C
+  4 =>  IV
```

Và một ví dụ cuối cùng phức tạp hơn:

```text
 1996 => MCMXCVI
----- => -------
 1000 => M
+ 900 =>  CM
+  90 =>    XC
+   5 =>      V
+   1 =>       I
```
