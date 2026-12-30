# Gợi ý

## Tổng quan

Bài tập này có nhiều cách giải tiềm năng và nhiều hướng tiếp cận bạn có thể đi.
Không có hướng nào rõ ràng là "tốt hơn" hướng khác, mặc dù một hướng cụ thể có thể thú vị hơn hoặc phù hợp hơn với những gì bạn muốn học hoặc khám phá ngay lúc này.
Một số hướng có thể đánh đổi tốc độ lấy sự rõ ràng, trong khi những hướng khác có thể tốn nhiều bộ nhớ hơn nhưng lại dễ mở rộng hoặc dễ bảo trì hơn.
Chúng ta khuyến khích bạn thử nhiều hơn một chiến lược để xem điều gì xảy ra.

_______
- Python có một bộ công cụ mạnh mẽ để làm việc với chuỗi.
  [`str.split`][str.split], [`str.replace`][str.replace], [`str.lower`][str.lower] và [`str.strip`][str.strip] có thể đặc biệt hữu ích với thử thách này.
- Các method của chuỗi có thể được nối chuỗi với nhau (_miễn là method đó trả về một `str`_).
- Trong khi `str.split()` rất _cụ thể_, `str.strip()` hoạt động khác và cho phép nhiều tổ hợp ký tự.
- Module [`string`][string] (khác với `str`) có một số hằng số hữu ích cho việc lọc và so sánh khi xử lý chuỗi.
________

- [Dictionary][dict] có thể hữu ích để thống kê khi các phần tử (key) xuất hiện nhiều hơn một lần trong chuỗi.
- [`dict.setdefault()`][dict.setdefault] có thể giúp xử lý khi một key có thể bị thiếu trong dictionary.
- Module [Collections][collections] triển khai một số kiểu con rất hữu ích cho `dict` (dictionary) cốt lõi, được thiết kế riêng cho những việc như [đếm tần suất][collections.counter].
________
- Việc khám phá module [`re`][re] và biểu thức chính quy (*regular expression*) có thể rất thú vị, nhưng không hề bắt buộc để giải bài tập này.
- [Regex101][regex101] rất hữu ích để thử nghiệm logic của biểu thức chính quy.
- Cả [`re.sub`][re.sub] và [`re.findall`][re.findall] đều có thể là những chiến lược thú vị để áp dụng.
________
- [Comprehension][comprehensions] thường có thể "làm phẳng" các vòng lặp nơi các phần tử đang được thêm vào một `list` hoặc chèn vào một `dict`.
- [Biểu thức generator][generator expressions] thường có thể "thay thế" cho một list comprehension khi cần một đối tượng khả lặp (*iterable*).
  Biểu thức generator được đánh giá theo kiểu "lười" (lazy) và chiếm ít không gian bộ nhớ hơn so với list comprehension tương ứng.


[collections.counter]: https://docs.python.org/3/library/collections.html#collections.Counter
[collections]: https://docs.python.org/3/library/collections.html#module-collections
[comprehensions]: https://treyhunner.com/2015/12/python-list-comprehensions-now-in-color/
[dict.setdefault]: https://docs.python.org/3/library/stdtypes.html#dict.setdefault
[dict]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[generator expressions]: https://dbader.org/blog/python-generator-expressions
[re.findall]: https://docs.python.org/3/library/re.html?highlight=re#re.findall
[re.sub]: https://docs.python.org/3/library/re.html?highlight=re#re.sub
[re]: https://docs.python.org/3/library/re.html?highlight=re#module-re
[regex101]: https://regex101.com/
[str.lower]: https://docs.python.org/3/library/stdtypes.html#str.lower
[str.replace]: https://docs.python.org/3/library/stdtypes.html#str.replace
[str.split]: https://docs.python.org/3/library/stdtypes.html#str.split
[str.strip]: https://docs.python.org/3/library/stdtypes.html#str.strip
[string]: https://docs.python.org/3/library/string.html
