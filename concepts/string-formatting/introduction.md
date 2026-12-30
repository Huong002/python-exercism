# Giới thiệu

[Zen of Python][zen-of-python] khẳng định rằng nên có "một cách _rõ ràng_ để làm một việc gì đó trong Python".
Từ Python 3.6+, [**nội suy chuỗi trực tiếp**][string-interpolation] ([**`f-string`s**][f-string]) thường là cách rõ ràng và được ưu tiên để định dạng chuỗi:

```python
>>> adjective = "easy"
>>> f"This is an {adjective} way to format strings!"
'This is an easy way to format strings!'
```

Tuy nhiên, xét đến lịch sử lâu dài và nhiều trường hợp sử dụng khác nhau của Python, không có gì ngạc nhiên khi có **ba** cách phổ biến khác để định dạng chuỗi trong Python:

1. [`str.format()`][str-format] rất linh hoạt, mạnh mẽ và tương thích với cả [`gnu gettext`][gettext] lẫn hầu hết các phiên bản Python.
2. Nếu bạn cần sự đơn giản, an toàn và/hoặc quốc tế hoá ở mức cao, bạn có thể dùng [`string.Template()`][string-template] để giảm thiểu rủi ro khi xử lý dữ liệu đầu vào và để bọc các chuỗi dịch.
3. Toán tử `%` thường được xem là đã lỗi thời đối với mã mới, dù nó vẫn hoạt động trong Python hiện đại.
  Chủ yếu chỉ nên dùng nó để tương thích với các codebase cũ hơn.
  Định dạng bằng `%` có thể gây lỗi khi hiển thị ký tự không phải ASCII và Unicode, đồng thời dễ phát sinh lỗi hơn và có ít tính năng hơn các phương pháp khác.
  Hãy kiểm tra chi tiết hỗ trợ của bản phân phối Python bạn đang dùng nếu có ý định sử dụng nó.

Nếu muốn tìm hiểu sâu hơn, [mọi điều về định dạng chuỗi][all-about-formatting] và [Python String Formatting Best Practices][formatting-best-practices] là những điểm khởi đầu tốt.

[all-about-formatting]: https://realpython.com/python-formatted-output
[f-string]: https://docs.python.org/3/reference/lexical_analysis.html#f-strings
[formatting-best-practices]: https://realpython.com/python-string-formatting/
[gettext]: https://docs.python.org/3/library/gettext.html
[str-format]: https://realpython.com/python-string-formatting/#2-new-style-string-formatting-strformat
[string-interpolation]: https://en.wikipedia.org/wiki/String_interpolation
[string-template]: https://docs.python.org/3/library/string.html#string.Template
[zen-of-python]: https://www.python.org/dev/peps/pep-0020/
