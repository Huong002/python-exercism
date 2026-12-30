# Hướng dẫn

Hãy cài đặt mật mã Atbash, một hệ thống mã hoá cổ đại ra đời ở Trung Đông.

Mật mã Atbash là một mật mã thay thế đơn giản dựa trên việc đảo ngược toàn bộ bảng chữ cái.
Chữ cái đầu tiên được thay bằng chữ cái cuối cùng, chữ cái thứ hai được thay bằng chữ cái áp chót, và cứ tiếp tục như vậy.

Mật mã Atbash cho bảng chữ cái Latin sẽ như sau:

```text
Plain:  abcdefghijklmnopqrstuvwxyz
Cipher: zyxwvutsrqponmlkjihgfedcba
```

Đây là một mật mã rất yếu vì nó chỉ có một khoá duy nhất và là mật mã thay thế đơn bảng đơn giản.
Tuy nhiên, điều này có thể không phải là vấn đề vào thời kỳ của mật mã này.

Bản mã được viết thành các nhóm có độ dài cố định, kích thước nhóm truyền thống là 5 chữ cái, giữ nguyên các chữ số và loại bỏ dấu câu.
Điều này nhằm làm khó việc đoán nội dung dựa trên ranh giới từ.
Toàn bộ văn bản sẽ được mã hoá thành chữ thường.

## Ví dụ

- Mã hoá `test` cho ra `gvhg`
- Mã hoá `x123 yes` cho ra `c123b vh`
- Giải mã `gvhg` cho ra `test`
- Giải mã `gsvjf rxpyi ldmul cqfnk hlevi gsvoz abwlt` cho ra `thequickbrownfoxjumpsoverthelazydog`
