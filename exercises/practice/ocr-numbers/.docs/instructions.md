# Hướng dẫn

Nhận dạng ký tự quang học hay OCR là phần mềm chuyển đổi hình ảnh chứa văn bản thành văn bản mà máy có thể đọc được.
Cho một lưới các ký tự biểu diễn một vài chữ số, hãy chuyển đổi lưới đó thành một chuỗi (*string*) các chữ số.
Nếu lưới có nhiều hàng ô, các hàng cần được phân tách trong đầu ra bằng dấu `","`.

- Lưới được tạo thành từ một hoặc nhiều dòng ô.
- Mỗi dòng của lưới được tạo thành từ một hoặc nhiều ô.
- Mỗi ô rộng ba cột và cao bốn hàng (3x4), biểu diễn một chữ số.
- Các chữ số được vẽ bằng dấu gạch đứng (`"|"`), dấu gạch dưới (`"_"`) và dấu cách (`" "`).

## Các trường hợp biên

- Nếu đầu vào không có kích thước hợp lệ, chương trình của bạn cần báo lỗi.
- Nếu đầu vào có kích thước đúng nhưng một ô không thể nhận dạng, chương trình của bạn cần xuất ra `"?"` cho ký tự đó.

## Ví dụ

Đầu vào sau đây (không bao gồm phần chú thích) được chuyển đổi thành `"1234567890"`.

```text
      _  _     _  _  _  _  _  _  #
    | _| _||_||_ |_   ||_||_|| | # Decimal numbers.
    ||_  _|  | _||_|  ||_| _||_| #
                                 # The fourth line is always blank.
```

Đầu vào sau đây được chuyển đổi thành `"123,456,789"`.

<!-- prettier-ignore-start -->

```text
    _  _ 
  | _| _|
  ||_  _|
         
    _  _ 
|_||_ |_ 
  | _||_|
         
 _  _  _ 
  ||_||_|
  ||_| _|
         
```

<!-- prettier-ignore-end -->
