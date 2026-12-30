# Gợi ý

## Tổng quan

Chỉ dùng f-strings hoặc method `format()` để tạo một tờ rơi chứa thông tin cơ bản về một sự kiện.

- [Giới thiệu về định dạng chuỗi (*string*) trong Python][str-f-strings-docs]
- [Bài viết trên realpython.com][realpython-article]

## 1. Viết hoa tiêu đề

- Viết hoa chữ cái đầu của tiêu đề bằng method `capitalize` của `str`.

## 2. Định dạng ngày tháng

- `date` cần được định dạng thủ công bằng `f''` hoặc `''.format()`.
- `date` cần dùng định dạng: 'Month day, year'.

## 3. Hiển thị các ký tự Unicode dưới dạng biểu tượng

- Một cách để hiển thị bằng `format` là dùng tiền tố Unicode `u'{}'`.

## 4. Hiển thị tờ rơi hoàn chỉnh

- Tìm đúng [trường format_spec][formatspec-docs] để căn chỉnh các dấu hoa thị và ký tự.
- Phần 1 là `header` ở dạng chuỗi đã viết hoa chữ cái đầu.
- Phần 2 là `date`.
- Phần 3 là danh sách nghệ sĩ, mỗi nghệ sĩ đi kèm ký tự Unicode có cùng chỉ số (*index*).
- Mỗi dòng cần chứa đúng 20 ký tự.
- Viết mã ngắn gọn để thêm các dòng trống cần thiết giữa mỗi phần.
- Nếu không truyền ngày tháng, hãy thay bằng một dòng trống.

```python
******************** # 20 asterisks
*                  *
*     'Header'     * # capitalized header
*                  *
* Month day, year  * # Optional date
*                  *
* Artist1       ⑴ * # Artist list from 1 to 4
* Artist2       ⑵ *
* Artist3       ⑶ *
* Artist4       ⑷ *
*                  *
********************
```

[str-f-strings-docs]: https://docs.python.org/3/reference/lexical_analysis.html#f-strings
[realpython-article]: https://realpython.com/python-formatted-output/
[formatspec-docs]: https://docs.python.org/3/library/string.html#formatspec
