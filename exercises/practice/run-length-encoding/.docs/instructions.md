<a id="instructions"></a>
# Hướng dẫn

Hãy cài đặt nén và giải nén theo độ dài dãy lặp (*run-length encoding* - RLE).

Mã hoá độ dài dãy lặp (RLE) là một dạng nén dữ liệu đơn giản, trong đó các dãy lặp (các phần tử dữ liệu liên tiếp giống nhau) được thay thế chỉ bằng một giá trị dữ liệu và số lần xuất hiện.

Ví dụ, chúng ta có thể biểu diễn 53 ký tự ban đầu chỉ với 13 ký tự.

```text
"WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWB"  ->  "12WB12W3B24WB"
```

RLE cho phép tái tạo chính xác hoàn toàn dữ liệu gốc từ dữ liệu đã nén, nên đây là phương pháp nén dữ liệu không mất mát (*lossless data compression*).

```text
"AABCCCDEEEE"  ->  "2AB3CD4E"  ->  "AABCCCDEEEE"
```

Để đơn giản, bạn có thể giả định rằng chuỗi chưa mã hoá chỉ chứa các chữ cái từ A đến Z (chữ thường hoặc chữ hoa) và khoảng trắng.
Nhờ vậy, dữ liệu cần mã hoá sẽ không bao giờ chứa chữ số nào, và các chữ số bên trong dữ liệu cần giải nén luôn biểu thị số lần lặp của ký tự ngay sau đó.
