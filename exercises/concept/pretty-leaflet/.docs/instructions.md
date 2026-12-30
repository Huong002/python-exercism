# Hướng dẫn

Người quen của bạn là Erin cần in hàng nghìn tờ rơi cho nhiều sự kiện khác nhau và nhờ bạn giúp đỡ!
Họ yêu cầu bạn tạo bố cục cho một tờ rơi gồm tiêu đề, ngày tháng tuỳ chọn và danh sách nghệ sĩ — mỗi người đi kèm với một _biểu tượng Unicode_.
Mục tiêu là `print` và phân phát thiết kế tờ rơi mới cực ngầu của bạn — và bạn sẽ cần tất cả kỹ năng định dạng chuỗi (*string*) trong Python để hoàn thành.

## 1. Tạo lớp với tiêu đề viết hoa

Hàm `capitalize_header` cần nhận vào tên một sự kiện và trả về phiên bản đã viết hoa chữ cái đầu của tên sự kiện đó.

```python
>>> capitalize_header("fan meetup")
"Fan meetup"
```

## 2. Định dạng ngày tháng

Hãy tạo một method mới tên `format_date` nhận vào một `list` chứa ngày, tháng và năm.
Nó hiển thị ngày tháng đã được định dạng theo mẫu `<month_name> <date>, <year>`.

```python
>>> convert_date([9, 4, 2020])
>>> leaflet.date
"April 9, 2020"
>>> leaflet.set_date([13, 5, 2030])
>>> leaflet.date
"May 13, 2030"
```

## 3. Hiển thị các mã điểm Unicode dưới dạng biểu tượng

Khi method `display_icons` được gọi, danh sách các mã điểm Unicode truyền vào cần được kết xuất và trả về dưới dạng một `list` các _biểu tượng_.

```python
>>> leaflet.display_icons(['\U00000040', '\U0001D70B'])
['@', '𝜋']
```

## 4. Hiển thị tờ rơi hoàn chỉnh

Giờ bạn sẽ sử dụng tất cả các hàm ở trên và kết hợp chúng trong hàm `print_leaflet`.
Hàm cần nhận vào `event_name`, một danh sách `icons`, một danh sách `authors` và một danh sách `event_date`.

Áp phích cần tuân theo bố cục bên dưới.

Tờ rơi có bố cục cụ thể hình chữ nhật:

- Hàng đầu tiên và hàng cuối cùng chứa 20 dấu hoa thị `"*"`.
- Mỗi phần được ngăn cách bởi một dòng trống ở phía trên và phía dưới.
- Một dòng trống chỉ chứa một dấu hoa thị ở đầu và một dấu hoa thị ở cuối.
- Phần đầu tiên là tiêu đề của tờ rơi, tiêu đề này được viết hoa chữ cái đầu.
- Phần thứ hai là ngày tháng tuỳ chọn; nếu không truyền ngày, phần này sẽ là một dòng trống.
- Phần thứ ba và cuối cùng là danh sách các nghệ sĩ, mỗi nghệ sĩ đi kèm biểu tượng tương ứng.

```python
********************
*                  *
*    'Concert'     *
*                  *
*  June 22, 2020   *
*                  *
* John         🎸  *
* Benjamin     🎤  *
* Max          🎹  *
*                  *
********************
```
