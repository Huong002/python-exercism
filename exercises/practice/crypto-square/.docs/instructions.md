# Hướng dẫn

Triển khai phương pháp cổ điển để tạo thông điệp bí mật có tên là mã vuông (*square code*).

Cho một văn bản tiếng Anh, hãy xuất ra phiên bản đã mã hoá của văn bản đó.

Đầu tiên, đầu vào được chuẩn hoá: khoảng trắng và dấu câu bị xoá khỏi văn bản tiếng Anh và toàn bộ thông điệp được chuyển thành chữ thường.

Sau đó, các ký tự đã chuẩn hoá được chia thành các hàng.
Các hàng này có thể được xem là tạo thành một hình chữ nhật khi in kèm ký tự xuống dòng xen kẽ.

Ví dụ, câu

```text
"If man was meant to stay on the ground, god would have given us roots."
```

được chuẩn hoá thành:

```text
"ifmanwasmeanttostayonthegroundgodwouldhavegivenusroots"
```

Văn bản gốc cần được sắp xếp thành một hình chữ nhật càng gần hình vuông càng tốt.
Kích thước của hình chữ nhật được quyết định bởi độ dài của thông điệp.

Nếu `c` là số cột và `r` là số hàng, thì với hình chữ nhật `r` x `c`, hãy tìm số nguyên `c` nhỏ nhất thoả mãn:

- `r * c >= length of message`,
- và `c >= r`,
- và `c - r <= 1`.

Văn bản đã chuẩn hoá của chúng ta dài 54 ký tự, tương ứng với hình chữ nhật có `c = 8` và `r = 7`:

```text
"ifmanwas"
"meanttos"
"tayonthe"
"groundgo"
"dwouldha"
"vegivenu"
"sroots  "
```

Thông điệp mã hoá thu được bằng cách đọc dọc theo từng cột từ trái sang phải.

Thông điệp trên được mã hoá thành:

```text
"imtgdvsfearwermayoogoanouuiontnnlvtwttddesaohghnsseoau"
```

Xuất ra văn bản đã mã hoá thành các cụm tạo thành hình chữ nhật hoàn chỉnh `(r X c)`, gồm `c` cụm có độ dài `r`, phân tách nhau bằng dấu cách.
Với những cụm ngắn hơn `n` ký tự so với hình chữ nhật hoàn chỉnh, hãy đệm thêm một dấu cách ở cuối mỗi trong `n` cụm cuối cùng.

```text
"imtgdvs fearwer mayoogo anouuio ntnnlvt wttddes aohghn  sseoau "
```

Lưu ý rằng nếu xếp chồng các cụm này lại, chúng ta có thể giải mã trực quan bản mã về lại thông điệp ban đầu:

```text
"imtgdvs"
"fearwer"
"mayoogo"
"anouuio"
"ntnnlvt"
"wttddes"
"aohghn "
"sseoau "
```
