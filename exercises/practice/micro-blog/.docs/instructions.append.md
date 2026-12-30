# Phần bổ sung hướng dẫn


## Cách bài tập này được triển khai trong Python

Microblog yêu cầu bạn cắt ngắn các chuỗi đầu vào còn 5 ký tự.
Nhưng có một [sự khác biệt giữa những gì người đọc _hiểu_ là 5 ký tự và những gì máy tính hiểu là các phần tử của một chuỗi][how-unicode-actually-works].
Trong phiên bản này, chúng tôi yêu cầu bạn cắt ngắn chuỗi đầu vào thành 5 ký tự **_người dùng nhìn thấy_**, và cắt bỏ mọi khoảng trắng thừa ở cuối.
Tuy nhiên, khoảng trắng _giữa các từ_ vẫn tính vào giới hạn ký tự, và việc khoảng trắng có được coi là "ở cuối" hay không còn phụ thuộc vào cách nó được hiển thị (tức là khác nhau tuỳ ngôn ngữ viết từ trái sang phải hay từ phải sang trái).


Bài tập này sử dụng các tính năng được giới thiệu trong [`Python 3.15.2`][whats-new-in-3.15.2].
Đặc biệt là các thay đổi đối với [module unicodedata][unicodedata] và cơ sở dữ liệu Unicode đi kèm với Python lõi.
Để biết thêm thông tin, xem:

- [Short Introduction to Unicode and UTF-8][short-intro-to-unicode-utf8]
- [Unicode Facts You Should Know][unicode-facts]
- [Unicode How-To from the Python Docs][how-to-unicode]
- [Unicode 17 (_phiên bản dùng trong Python 3.15.2_)][unicode-17]
- [Unicode DB][unicode-db]


Dù _có thể_ giải bài tập này ở các phiên bản Python cũ hơn, việc đó rất khó nếu không dùng thư viện bên thứ ba.

Nếu bạn muốn thử sức với việc phân tích thủ công mà không dùng thư viện bên thứ ba hay Python `3.15.2`, các tài nguyên sau có thể hữu ích:

- [Unicode Text Segmentation][unicode-text-segmentation]
- [Let's Stop Ascribing Meaning to Code Points][no-meaning-codepoints]
- [Breaking Our Latin-1 Assumptions][assuming-latin-1]
- [The Dark Corners of Unicode][unicode-dark]
- [String Length Differs Between Programming Languages][unicode-string-length]
- [Unicode Characters, Code Points, and Graphemes in Regular Expressions][regex-unicode]
- [Unicode Boundaries in Regex][unicode-boundaries-in-regex]
- [Grapheme Clusters and Terminal Emulators][graphemes-and-terminals]


[assuming-latin-1]: https://manishearth.github.io/blog/2017/01/15/breaking-our-latin-1-assumptions/
[graphemes-and-terminals]: https://mitchellh.com/writing/grapheme-clusters-in-terminals
[how-to-unicode]: https://docs.python.org/3/howto/unicode.html#unicode-howto
[how-unicode-actually-works]: https://dev.to/neuraldownload/how-unicode-actually-works-jdf
[no-meaning-codepoints]: https://manishearth.github.io/blog/2017/01/14/stop-ascribing-meaning-to-unicode-code-points/
[regex-unicode]: https://www.regular-expressions.info/unicodechars.html
[short-intro-to-unicode-utf8]: https://adamadam.blog/2025/03/28/short-introduction-to-unicode-and-utf-8/
[unicode-17]: https://www.unicode.org/versions/Unicode17.0.0/
[unicode-boundaries-in-regex]: https://www.regular-expressions.info/unicodeboundaries.html
[unicode-dark]: https://eev.ee/blog/2015/09/12/dark-corners-of-unicode/
[unicode-db]: https://www.unicode.org/Public/17.0.0/ucd/
[unicode-facts]: https://adamadam.blog/2025/04/22/unicode-facts-you-should-know/
[unicode-string-length]: https://adamadam.blog/2025/04/23/string-length-differs-between-programming-languages/
[unicode-text-segmentation]: https://www.unicode.org/reports/tr29/
[unicodedata]: https://docs.python.org/3/library/unicodedata.html
[whats-new-in-3.15.2]: https://docs.python.org/3/whatsnew/3.15.html
