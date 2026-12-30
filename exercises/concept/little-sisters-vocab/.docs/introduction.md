# Giới thiệu

Một `str` trong Python là một [sequence bất biến][text sequence] (*immutable*) gồm các [code point Unicode][unicode code points].
Các code point này có thể bao gồm chữ cái, dấu phụ, ký tự định vị, số, ký hiệu tiền tệ, emoji, dấu câu, ký tự khoảng trắng, xuống dòng, và nhiều loại khác.
Vì là bất biến, giá trị của đối tượng `str` trong bộ nhớ không bao giờ thay đổi; các method có vẻ như sửa đổi chuỗi thực chất trả về một bản sao hoặc thực thể mới của đối tượng `str` đó.


Bạn có thể khai báo `str` literal bằng dấu nháy đơn `'` hoặc nháy kép `"`.
Ký tự escape `\` có thể được dùng khi cần thiết.


```python

>>> single_quoted = 'These allow "double quoting" without "escape" characters.'

>>> double_quoted = "These allow embedded 'single quoting', so you don't have to use an 'escape' character."

>>> escapes = 'If needed, a \'slash\' can be used as an escape character within a string when switching quote styles won\'t work.'
```

Chuỗi nhiều dòng được khai báo bằng `'''` hoặc `"""`.


```python
>>> triple_quoted =  '''Three single quotes or "double quotes" in a row allow for multi-line string literals.
  Line break characters, tabs and other whitespace are fully supported.

  You\'ll most often encounter these as "doc strings" or "doc tests" written just below the first line of a function or class definition.
    They\'re often used with auto documentation ✍ tools.
    '''
```

Bạn có thể nối chuỗi bằng toán tử `+`.
Tuy nhiên bạn nên hạn chế dùng cách này vì hiệu năng không cao và khó bảo trì.


```python
language = "Ukrainian"
number = "nine"
word = "дев'ять"

sentence = word + " " + "means" + " " + number + " in " + language + "."

>>> print(sentence)
...
"дев'ять means nine in Ukrainian."
```

Nếu cần ghép một `list`, `tuple`, `set` hoặc tập hợp các chuỗi rời rạc thành một `str` duy nhất, [`<str>.join(<iterable>)`][str-join] là lựa chọn tốt hơn:


```python
# str.join() makes a new string from the iterables elements.
>>> chickens = ["hen", "egg", "rooster"] # Lists are iterable.
>>> ' '.join(chickens)
'hen egg rooster'

# Any string can be used as the joining element.
>>> ' :: '.join(chickens)
'hen :: egg :: rooster'

>>> ' 🌿 '.join(chickens)
'hen 🌿 egg 🌿 rooster'


# Any iterable can be used as input.
>>> flowers = ("rose", "daisy", "carnation")  # Tuples are iterable.
>>> '*-*'.join(flowers)
'rose*-*daisy*-*carnation'

>>> flowers = {"rose", "daisy", "carnation"}  # Sets are iterable, but output order is not guaranteed.
>>> '*-*'.join(flowers)
'rose*-*carnation*-*daisy'

>>> phrase = "This is my string"  # Strings are iterable, but be careful!
>>> '..'.join(phrase)
'T..h..i..s.. ..i..s.. ..m..y.. ..s..t..r..i..n..g'


# Separators are inserted **between** elements, but can be any string (including spaces).
# This can be exploited for interesting effects.
>>> under_words = ['under', 'current', 'sea', 'pin', 'dog', 'lay']
>>> separator = ' ⤴️ under'
>>> separator.join(under_words)
'under ⤴️ undercurrent ⤴️ undersea ⤴️ underpin ⤴️ underdog ⤴️ underlay'

# The separator can be composed different ways, as long as the result is a string.
>>> upper_words = ['upper', 'crust', 'case', 'classmen', 'most', 'cut']
>>> separator = ' 🌟 ' + upper_words[0]
>>> separator.join(upper_words)
 'upper 🌟 uppercrust 🌟 uppercase 🌟 upperclassmen 🌟 uppermost 🌟 uppercut'
```

Các code point trong một `str` có thể được tham chiếu bằng chỉ số `0-based index` tính từ trái sang:


```python
creative = '창의적인'

>>> creative[0]
'창'

>>> creative[2]
'적'

>>> creative[3]
'인'
```

Indexing cũng hoạt động từ phải sang, bắt đầu bằng chỉ số `-1-based index`:


```python
creative = '창의적인'

>>> creative[-4]
'창'

>>> creative[-2]
'적'

>>> creative[-1]
'인'

```

Python không có kiểu "character" hay "rune" riêng biệt, nên việc indexing một chuỗi sẽ tạo ra một `str` mới có độ dài 1:


```python

>>> website = "exercism"
>>> type(website[0])
<class 'str'>

>>> len(website[0])
1

>>> website[0] == website[0:1] == 'e'
True
```

Bạn có thể trích xuất chuỗi con bằng _cú pháp slice_, dùng [`<str>[<start>:stop:<step>]`][common sequence operations] để tạo ra một chuỗi mới.
Kết quả sẽ không bao gồm chỉ số `stop`.
Nếu không truyền `start`, chỉ số bắt đầu sẽ là 0.
Nếu không truyền `stop`, chỉ số `stop` sẽ là cuối chuỗi.


```python
moon_and_stars = '🌟🌟🌙🌟🌟⭐'
sun_and_moon = '🌞🌙🌞🌙🌞🌙🌞🌙🌞'

>>> moon_and_stars[1:4]
'🌟🌙🌟'

>>> moon_and_stars[:3]
'🌟🌟🌙'

>>> moon_and_stars[3:]
'🌟🌟⭐'

>>> moon_and_stars[:-1]
'🌟🌟🌙🌟🌟'

>>> moon_and_stars[:-3]
'🌟🌟🌙'

>>> sun_and_moon[::2]
'🌞🌞🌞🌞🌞'

>>> sun_and_moon[:-2:2]
'🌞🌞🌞🌞'

>>> sun_and_moon[1:-1:2]
'🌙🌙🌙🌙'
```

Chuỗi cũng có thể được tách thành các chuỗi nhỏ hơn bằng [`<str>.split(<separator>)`][str-split], trả về một `list` các chuỗi con.
Sau đó bạn có thể tiếp tục indexing hoặc tách `list` đó nếu cần.
Khi gọi `<str>.split()` không có đối số (*argument*), chuỗi sẽ được tách theo khoảng trắng.


```python
>>> cat_ipsum = "Destroy house in 5 seconds mock the hooman."
>>> cat_ipsum.split()
...
['Destroy', 'house', 'in', '5', 'seconds', 'mock', 'the', 'hooman.']


>>> cat_ipsum.split()[-1]
'hooman.'


>>> cat_words = "feline, four-footed, ferocious, furry"
>>> cat_words.split(', ')
...
['feline', 'four-footed', 'ferocious', 'furry']
```

Chuỗi phân tách cho `<str>.split()` có thể dài hơn một ký tự.
**Toàn bộ chuỗi** sẽ được dùng để so khớp khi tách.


```python

>>> colors = """red,
orange,
green,
purple,
yellow"""

>>> colors.split(',\n')
['red', 'orange', 'green', 'purple', 'yellow']
```

Chuỗi hỗ trợ đầy đủ các [thao tác sequence thông dụng][common sequence operations].
Bạn có thể lặp qua từng code point bằng `for item in <str>`.
Bạn cũng có thể lặp qua cả chỉ số _và_ phần tử bằng `for index, item in enumerate(<str>)`.


```python

>>> exercise = 'လေ့ကျင့်'

# Note that there are more code points than perceived glyphs or characters
>>> for code_point in exercise:
...    print(code_point)
...
လ
ေ
့
က
ျ
င
်
့

# Using enumerate will give both the value and index position of each element.
>>> for index, code_point in enumerate(exercise):
...    print(index, ": ", code_point)
...
0 :  လ
1 :  ေ
2 :  ့
3 :  က
4 :  ျ
5 :  င
6 :  ်
7 :  ့
```


[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[str-join]: https://docs.python.org/3/library/stdtypes.html#str.join
[str-split]: https://docs.python.org/3/library/stdtypes.html#str.split
[text sequence]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[unicode code points]: https://stackoverflow.com/questions/27331819/whats-the-difference-between-a-character-a-code-point-a-glyph-and-a-grapheme
