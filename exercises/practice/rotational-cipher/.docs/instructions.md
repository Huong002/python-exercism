<a id="instructions"></a>
# Hướng dẫn

Hãy cài đặt mật mã xoay (*rotational cipher*), đôi khi còn được gọi là mật mã Caesar.

Mật mã Caesar là một mật mã dịch chuyển đơn giản dựa trên việc hoán vị toàn bộ chữ cái trong bảng chữ cái bằng một khoá số nguyên nằm trong khoảng từ `0` đến `26`.
Việc dùng khoá `0` hoặc `26` sẽ luôn cho ra cùng một kết quả đầu ra nhờ phép toán modulo.
Mỗi chữ cái được dịch chuyển một số vị trí bằng đúng giá trị của khoá.

Ký hiệu chung cho mật mã xoay là `ROT + <key>`.
Loại mật mã xoay phổ biến nhất là `ROT13`.

Một phép `ROT13` trên bảng chữ cái Latin sẽ như sau:

```text
Plain:  abcdefghijklmnopqrstuvwxyz
Cipher: nopqrstuvwxyzabcdefghijklm
```

Mật mã này mạnh hơn mật mã Atbash vì nó có 27 khoá khả dĩ và 25 khoá dùng được.

Bản mã được viết ra với cùng định dạng như đầu vào, bao gồm cả khoảng trắng và dấu câu.

<a id="examples"></a>
## Ví dụ

- ROT5 `omg` cho ra `trl`
- ROT0 `c` cho ra `c`
- ROT26 `Cool` cho ra `Cool`
- ROT13 `The quick brown fox jumps over the lazy dog.` cho ra `Gur dhvpx oebja sbk whzcf bire gur ynml qbt.`
- ROT13 `Gur dhvpx oebja sbk whzcf bire gur ynml qbt.` cho ra `The quick brown fox jumps over the lazy dog.`
