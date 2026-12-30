# Hướng dẫn

Bạn vừa phát hiện một khoảng trống trên thị trường mạng xã hội dành cho các bài đăng cực ngắn.
Giờ đây khi Twitter đã cho phép bài đăng 280 ký tự, những người muốn cập nhật trạng thái nhanh không còn được phục vụ nữa.
Bạn quyết định tạo ra mạng xã hội của riêng mình.

Để sản phẩm trở nên nổi bật, bạn làm nó cực đoan và chỉ cho phép bài đăng tối đa 5 ký tự.
Mọi bài đăng dài hơn 5 ký tự đều phải được cắt ngắn còn 5 ký tự.

Để người dùng có thể thể hiện bản thân trọn vẹn, bạn cho phép Emoji và các ký tự Unicode khác.

Nhiệm vụ là cắt ngắn các chuỗi đầu vào còn 5 ký tự.

## Bảng mã văn bản

Văn bản lưu trữ dạng số phải được chuyển thành một dãy các byte.
Có 3 cách phổ biến để ánh xạ ký tự sang byte.

- **ASCII** có thể mã hoá các ký tự tiếng Anh.
  Mọi ký tự đều dài chính xác 1 byte.
- **UTF-8** là một bảng mã văn bản Unicode.
  Mỗi ký tự chiếm từ 1 đến 4 byte.
- **UTF-16** là một bảng mã văn bản Unicode.
  Mỗi ký tự dài 2 hoặc 4 byte.

UTF-8 và UTF-16 đều là bảng mã Unicode, nghĩa là chúng có khả năng biểu diễn một phạm vi khổng lồ các ký tự bao gồm:

- Văn bản của hầu hết ngôn ngữ và hệ chữ viết trên thế giới
- Văn bản cổ
- Emoji

UTF-8 và UTF-16 đều là bảng mã có độ dài biến thiên, nghĩa là các ký tự khác nhau sẽ chiếm lượng không gian khác nhau.

Hãy xét chữ cái 'a' và emoji '😛'.
Trong UTF-16, chữ cái chiếm 2 byte nhưng emoji chiếm 4 byte.

Mẹo của bài tập này là sử dụng các API được thiết kế quanh ký tự Unicode (codepoint) thay vì codeunit Unicode.
