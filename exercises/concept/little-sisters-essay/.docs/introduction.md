# Giới thiệu

Lớp `str` cung cấp [nhiều method hữu ích][str methods] để làm việc và ghép chuỗi.
Các kỹ thuật này bao gồm tìm kiếm, làm sạch, tách, biến đổi, dịch ký tự, và nhiều thao tác khác.

Chuỗi là các [sequence][text sequence] gồm các [code point Unicode][unicode code points] — từng "ký tự" hoặc code point (_chuỗi có độ dài 1_) có thể được tham chiếu bằng chỉ số `0-based index` tính từ trái sang, hoặc chỉ số `-1-based index` tính từ phải sang.
Chuỗi hỗ trợ đầy đủ các [thao tác sequence thông dụng][common sequence operations].

Bạn có thể lặp qua chuỗi bằng cú pháp `for item in <str>` hoặc `for index, item in enumerate(<str>)`.
Bạn cũng có thể nối chuỗi bằng `<str> + <other str>` hoặc `<str>.join(<iterable>)`.

Chuỗi là _bất biến (*immutable*)_, nghĩa là giá trị của đối tượng `str` trong bộ nhớ không thể thay đổi.
Các hàm hoặc method thao tác trên `str` (_như những hàm chúng ta đang học ở đây_) sẽ trả về một `instance` mới của đối tượng `str` đó thay vì sửa đổi `str` gốc.

Dưới đây là một số method chuỗi tiêu biểu trong Python.
Để xem danh sách đầy đủ, bạn có thể tham khảo [lớp str][str methods] trong tài liệu Python.


[`<str>.title()`][str-title] phân tích chuỗi và viết hoa "ký tự" đầu tiên của mỗi "từ" tìm thấy.
Trong Python, hành vi này phụ thuộc rất nhiều vào [codec ngôn ngữ][codecs] được dùng và cách ngôn ngữ đó biểu diễn từ và ký tự.
Ngoài ra có thể còn có các quy tắc [locale][locale] áp dụng cho từng ngôn ngữ hoặc bộ ký tự.


```python
man_in_hat_th = 'ผู้ชายใส่หมวก'
man_in_hat_ru = 'мужчина в шляпе'
man_in_hat_ko = '모자를 쓴 남자'
man_in_hat_en = 'the man in the hat.'

>>> man_in_hat_th.title()
'ผู้ชายใส่หมวก'

>>> man_in_hat_ru.title()
'Мужчина В Шляпе'

>>> man_in_hat_ko.title()
'모자를 쓴 남자'

>> man_in_hat_en.title()
'The Man In The Hat.'
```

[`<str>.endswith(<suffix>)`][str-endswith] trả về `True` nếu chuỗi kết thúc bằng `<suffix>`, ngược lại trả về `False`.


```python
>>> 'My heart breaks. 💔'.endswith('💔')
True

>>> 'cheerfulness'.endswith('ness')
True

# Punctuation is part of the string, so needs to be included in any endswith match.
>>> 'Do you want to 💃?'.endswith('💃')
False

>> 'The quick brown fox jumped over the lazy dog.'.endswith('dog')
False
```

[`<str>.strip(<chars>)`][str-strip] trả về một bản sao của `str` đã xoá các ký tự `<chars>` ở đầu và cuối.
Các code point chỉ định trong `<chars>` không phải là tiền tố hay hậu tố — **mọi tổ hợp** của các code point đó đều sẽ bị xoá tính từ **cả hai đầu** chuỗi.
Nếu không chỉ định `<chars>`, mọi tổ hợp của các code point khoảng trắng sẽ bị xoá.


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


[`<str>.replace(<substring>, <replacement substring>)`][str-replace] trả về một bản sao của chuỗi trong đó mọi lần xuất hiện của `<substring>` được thay bằng `<replacement substring>`.

Đoạn trích dùng bên dưới lấy từ [The Hunting of the Snark][The Hunting of the Snark] của [Lewis Carroll][Lewis Carroll].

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

[Lewis Carroll]: https://www.poetryfoundation.org/poets/lewis-carroll
[The Hunting of the Snark]: https://www.poetryfoundation.org/poems/43909/the-hunting-of-the-snark
[codecs]: https://docs.python.org/3/library/codecs.html
[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[locale]: https://docs.python.org/3/library/locale.html#module-locale
[str methods]: https://docs.python.org/3/library/stdtypes.html#string-methods
[str-endswith]: https://docs.python.org/3/library/stdtypes.html#str.endswith
[str-replace]: https://docs.python.org/3/library/stdtypes.html#str.replace
[str-strip]: https://docs.python.org/3/library/stdtypes.html#str.strip
[str-title]: https://docs.python.org/3/library/stdtypes.html#str.title
[text sequence]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[unicode code points]: https://stackoverflow.com/questions/27331819/whats-the-difference-between-a-character-a-code-point-a-glyph-and-a-grapheme
