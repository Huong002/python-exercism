<a id="string-methods"></a>
# Các method của chuỗi

Một `str` là một [dãy bất biến][text sequence] (*immutable*) gồm các [mã điểm Unicode][unicode code points] (*Unicode code points*).
Các mã điểm này có thể bao gồm chữ cái, dấu phụ, ký tự định vị, chữ số, ký hiệu tiền tệ, emoji, dấu câu, khoảng trắng, ký tự xuống dòng và nhiều loại khác.

Chuỗi hỗ trợ tất cả [các thao tác chung trên dãy][common sequence operations] và có thể duyệt qua bằng cú pháp `for item in <str>` hoặc `for index, item in enumerate(<str>)`.
Từng mã điểm riêng lẻ (_chuỗi có độ dài 1_) có thể được tham chiếu bằng chỉ số `0-based index` tính từ bên trái, hoặc `-1-based index` tính từ bên phải.

Chuỗi có thể được nối với nhau bằng `<str> + <other str>` hoặc `<str>.join(<iterable>)` và tách ra thông qua `<str>.split(<separator>)`.
Chúng cũng cung cấp nhiều tuỳ chọn định dạng và ghép nối khác.

Để làm việc sâu hơn với chuỗi, Python cung cấp một bộ [string methods][str-methods] phong phú cho việc tìm kiếm, làm sạch, biến đổi, dịch ký tự và nhiều thao tác khác.

Một số method của `str` thường dùng gồm:

- Kiểm tra tiền tố/hậu tố với `<str>.startswith(<substr>)` và `<str>.endswith(<substr>)`
- Thay đổi kiểu chữ hoa/thường với các method như `<str>.title()`, `<str>.upper()` / `<str>.lower()`, và `<str>.swapcase()`
- Xoá các ký tự ở đầu hoặc cuối chuỗi bằng `<str>.strip(<chars>)`, `<str>.lstrip(<chars>)`, hoặc `<str>.rstrip(<chars>)`
- Thay thế chuỗi con bằng method `<str>.replace(<old>, <new>)`

Vì mang tính *bất biến*, giá trị của một đối tượng `str` trong bộ nhớ không thể thay đổi; các method có vẻ như đang chỉnh sửa chuỗi thực chất đều trả về một bản sao hoặc thể hiện mới của đối tượng `str` đó.

[`<str>.endswith(<suffix>)`][str-endswith] trả về `True` nếu chuỗi kết thúc bằng `<suffix>`, ngược lại trả về `False`.

```python
>>> 'My heart breaks. 💔'.endswith('💔')
True

>>> 'cheerfulness'.endswith('ness')
True

# Punctuation is part of the string, so needs to be included in any endswith match.
>>> 'Do you want to 💃?'.endswith('💃')
False

>>> 'The quick brown fox jumped over the lazy dog.'.endswith('dog')
False
```

[`<str>.title()`][str-title] phân tích một chuỗi và viết hoa "ký tự" đầu tiên của mỗi "từ" tìm thấy.
Trong Python, hành vi này phụ thuộc rất nhiều vào [bộ mã ngôn ngữ][codecs] được dùng cũng như cách ngôn ngữ đó biểu diễn từ và ký tự.
Ngoài ra còn có thể áp dụng các quy tắc [locale][locale] cho một ngôn ngữ hoặc bộ ký tự nhất định.

```python
>>> man_in_hat_th = 'ผู้ชายใส่หมวก'
>>> man_in_hat_ru = 'мужчина в шляпе'
>>> man_in_hat_ko = '모자를 쓴 남자'
>>> man_in_hat_en = 'the man in the hat.'

>>> man_in_hat_th.title()
'ผู้ชายใส่หมวก'

>>> man_in_hat_ru.title()
'Мужчина В Шляпе'

>>> man_in_hat_ko.title()
'모자를 쓴 남자'

>> man_in_hat_en.title()
'The Man In The Hat.'
```

[`<str>.strip(<chars>)`][str-strip] trả về một bản sao của `str` đã xoá các ký tự `<chars>` ở đầu và cuối.
Các mã điểm được chỉ định trong `<chars>` không phải là một tiền tố hay hậu tố — **mọi tổ hợp** các mã điểm đó sẽ bị xoá tính từ **cả hai đầu** của chuỗi.
Nếu không chỉ định `<chars>`, tất cả các tổ hợp mã điểm khoảng trắng sẽ bị xoá.
Nếu bạn chỉ muốn xoá ở phía bên trái hoặc bên phải, có thể dùng `<str>.lstrip(<chars>)` và `<str>.rstrip(<chars>)`.

```python
# This will remove "https://", because it can be formed from "/stph:". 
>>> 'https://unicode.org/emoji/'.strip('/stph:')
'unicode.org/emoji'

# Removal of all whitespace from both ends of the str.
>>> '   🐪🐪🐪🌟🐪🐪🐪   '.strip()
'🐪🐪🐪🌟🐪🐪🐪'

>>> justification = 'оправдание'
>>> justification.strip('еина')
'оправд'

# Prefix and suffix in one step.
>>> 'unaddressed'.strip('dnue')
'address'

>>> '  unaddressed  '.strip('dnue ')
'address'
```

[`<str>.replace(<substring>, <replacement substring>)`][str-replace] trả về một bản sao của chuỗi trong đó mọi lần xuất hiện của `<substring>` đều được thay bằng `<replacement substring>`.

Đoạn trích dẫn dùng bên dưới lấy từ tác phẩm [The Hunting of the Snark][The Hunting of the Snark] của [Lewis Carroll][Lewis Carroll].

```python
# The Hunting of the Snark, by Lewis Carroll
>>> quote = '''
"Just the place for a Snark!" the Bellman cried,
   As he landed his crew with care;
Supporting each man on the top of the tide
   By a finger entwined in his hair.

"Just the place for a Snark! I have said it twice:
   That alone should encourage the crew.
Just the place for a Snark! I have said it thrice:
   What I tell you three times is true."
'''

>>> quote.replace('Snark', '🐲')
...
'\n"Just the place for a 🐲!" the Bellman cried,\n   As he landed his crew with care;\nSupporting each man on the top of the tide\n   By a finger entwined in his hair.\n\n"Just the place for a 🐲! I have said it twice:\n   That alone should encourage the crew.\nJust the place for a 🐲! I have said it thrice:\n   What I tell you three times is true."\n'

>>> 'bookkeeper'.replace('kk', 'k k')
'book keeper'
```

🌟**Mới thêm trong Python `3.9`**

Python `3.9` giới thiệu hai method mới cho chuỗi giúp việc xoá tiền tố và hậu tố trở nên dễ dàng hơn nhiều.

[`<str>.removeprefix(<substring>)`][removeprefix] trả về chuỗi đã bỏ tiền tố (`string[len(<substring>):]`).
Nếu `<substring>` không có mặt, một bản sao của chuỗi gốc sẽ được trả về.

```python
# removing a prefix
>>> 'TestHook'.removeprefix('Test')
'Hook'
>>> 'bookkeeper'.removeprefix('book')
'keeper'
```

[`<str>.removesuffix(<substring>)`][removesuffix] trả về chuỗi đã bỏ hậu tố (`string[:-len(substring)]`).
Nếu `<substring>` không có mặt, một bản sao của chuỗi gốc sẽ được trả về.

```python
# removing a suffix
>>> 'TestHook'.removesuffix('Hook')
'Test'
>>> 'bookkeeper'.removesuffix('keeper')
'book'
```

Để xem thêm ví dụ và các method khác, [bài hướng dẫn không chính thức][informal tutorial] là một điểm khởi đầu hay.
Tài liệu [How to Unicode][howto unicode] trong tài liệu Python cung cấp rất nhiều chi tiết về Unicode, mã hoá, byte và các lưu ý kỹ thuật khác khi làm việc với chuỗi trong Python.

Python cũng hỗ trợ biểu thức chính quy (*regular expression*) thông qua module `re`, nội dung này sẽ được đề cập trong một khái niệm sau.

[Lewis Carroll]: https://www.poetryfoundation.org/poets/lewis-carroll
[The Hunting of the Snark]: https://www.poetryfoundation.org/poems/43909/the-hunting-of-the-snark
[codecs]: https://docs.python.org/3/library/codecs.html
[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[howto unicode]: https://docs.python.org/3/howto/unicode.html
[informal tutorial]: https://docs.python.org/3/tutorial/introduction.html#strings
[locale]: https://docs.python.org/3/library/locale.html#module-locale
[removeprefix]: https://docs.python.org/3.9/library/stdtypes.html#str.removeprefix
[removesuffix]: https://docs.python.org/3.9/library/stdtypes.html#str.removesuffix
[str-endswith]: https://docs.python.org/3/library/stdtypes.html#str.endswith
[str-methods]: https://docs.python.org/3/library/stdtypes.html#string-methods
[str-replace]: https://docs.python.org/3/library/stdtypes.html#str.replace
[str-strip]: https://docs.python.org/3/library/stdtypes.html#str.strip
[str-title]: https://docs.python.org/3/library/stdtypes.html#str.title
[text sequence]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[unicode code points]: https://stackoverflow.com/questions/27331819/whats-the-difference-between-a-character-a-code-point-a-glyph-and-a-grapheme
