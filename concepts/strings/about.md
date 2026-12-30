<a id="about"></a>
# Tổng quan

Một `str` trong Python là một [dãy bất biến][text sequence] (*immutable*) gồm các [mã điểm Unicode][unicode code points] (*Unicode code points*).
Các mã điểm này có thể bao gồm chữ cái, dấu phụ, ký tự định vị, chữ số, ký hiệu tiền tệ, emoji, dấu câu, khoảng trắng, ký tự xuống dòng và nhiều loại khác.

Để tìm hiểu sâu hơn về thông tin mà một chuỗi mã hoá (hay _"làm thế nào máy tính biết cách chuyển các số 0 và 1 thành chữ cái?"_), [bài blog này luôn rất hữu ích][joel-on-text].
Tài liệu Python cũng cung cấp bài hướng dẫn rất chi tiết [unicode HOWTO][unicode how-to] thảo luận về cách Python hỗ trợ đặc tả Unicode trong các module `str`, `bytes` và `re`, các lưu ý về locale, cùng một số vấn đề thường gặp với việc mã hoá và chuyển đổi.

Chuỗi hỗ trợ tất cả [các thao tác chung trên dãy][common sequence operations] và có thể duyệt qua bằng cú pháp `for item in <str>` hoặc `for index, item in enumerate(<str>)`.
Từng mã điểm riêng lẻ (_chuỗi có độ dài 1_) có thể được tham chiếu bằng chỉ số `0-based index` tính từ bên trái, hoặc `-1-based index` tính từ bên phải.

Chuỗi có thể được nối bằng `<str> + <other str>` hoặc `<str>.join(<iterable>)` và tách ra thông qua `<str>.split(<separator>)`.
Chúng cũng cung cấp nhiều tuỳ chọn định dạng, ghép nối và tạo mẫu khác.

Một chuỗi `str` literal có thể được khai báo bằng dấu nháy đơn `'` hoặc nháy kép `"`.
Ký tự escape `\` luôn sẵn sàng khi cần.

```python

>>> single_quoted = 'These allow "double quoting" without "escape" characters.'

>>> double_quoted = "These allow embedded 'single quoting', so you don't have to use an 'escape' character."
```

Chuỗi nhiều dòng được khai báo bằng `'''` hoặc `"""`.

```python
>>> triple_quoted = '''Three single quotes or "double quotes" in a row allow for multi-line string literals.
  Line break characters, tabs and other whitespace is fully supported. Remember - The escape "\" character is also available if needed (as can be seen below). 
  
  You\'ll most often encounter multi-line strings as "doc strings" or "doc tests" written just below the first line of a function or class definition.
    They\'re often used with auto documentation ✍ tools.
    '''
```

Hàm tạo [`str(<object>)`][str-constructor] có thể dùng để tạo hoặc ép kiểu chuỗi từ các đối tượng khác:

```python
>>> my_number = 42
>>> str(my_number)
...
"42"
```

Mặc dù hàm tạo `str(<object>)` có thể dùng để ép kiểu hoặc chuyển đổi sang chuỗi, nó _**sẽ không duyệt qua**_ hay unpacking một đối tượng.
Điều này khác với hành vi của các hàm tạo dành cho những kiểu dữ liệu (*data type*) khác như `list()`, `set()`, `dict()`, hay `tuple()`, và có thể gây ra kết quả bất ngờ.

```python
>>> numbers = [1,3,5,7]
>>> str(numbers)
...
'[1,3,5,7]'
```

Các mã điểm bên trong một `str` có thể được tham chiếu bằng chỉ số `0-based index` tính từ bên trái:

```python
creative = '창의적인'

>>> creative[0]
'창'

>>> creative[2]
'적'

>>> creative[3]
'인'

```

Việc indexing cũng hoạt động từ bên phải, bắt đầu với chỉ số `-1-based index`:

```python
creative = '창의적인'

>>> creative[-4]
'창'

>>> creative[-2]
'적'

>>> creative[-1]
'인'

```

Trong Python không có kiểu "character" hay "rune" riêng biệt, nên việc indexing một chuỗi sẽ tạo ra một `str` mới có **độ dài 1**:

```python

>>> website = "exercism"
>>> type(website[0])
<class 'str'>

>>> len(website[0])
1

>>> website[0] == website[0:1] == 'e'
True
```

Bạn có thể chọn chuỗi con bằng cú pháp *slice*, sử dụng [`<str>[<start>:<stop>:<step>]`][common sequence operations] để tạo ra một chuỗi mới.
Kết quả sẽ không bao gồm chỉ số `stop`.
Nếu không cung cấp `start`, chỉ số bắt đầu sẽ là 0.
Nếu không cung cấp `stop`, chỉ số `stop` sẽ là cuối chuỗi.

```python
moon_and_stars = '🌟🌟🌙🌟🌟⭐'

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
```

Chuỗi cũng có thể được tách thành các chuỗi nhỏ hơn thông qua [`<str>.split(<separator>)`][str-split], hàm này trả về một `list` gồm các chuỗi con.
Dùng `<str>.split()` không có đối số (*argument*) nào sẽ tách chuỗi theo khoảng trắng.

```python
>>> cat_ipsum = "Destroy house in 5 seconds command the hooman."
>>> cat_ipsum.split()
...
['Destroy', 'house', 'in', '5', 'seconds', 'command', 'the', 'hooman.']


>>> cat_words = "feline, four-footed, ferocious, furry"
>>> cat_words.split(',')
...
['feline', ' four-footed', ' ferocious', ' furry']


>>> colors = """red,
orange,
green,
purple,
yellow"""

>>> colors.split(',\n')
['red', 'orange', 'green', 'purple', 'yellow']
```

Chuỗi có thể được nối bằng toán tử `+`.
Bạn chỉ nên hạn chế dùng cách này vì nó không thực sự tối ưu về hiệu năng và khó bảo trì.

```python
language = "Ukrainian"
number = "nine"
word = "дев'ять"

sentence = word + " " + "means" + " " + number + " in " + language + "."

>>> print(sentence)
...
"дев'ять means nine in Ukrainian."
```

Nếu cần ghép một `list`, `tuple`, `set` hay một tập hợp các chuỗi rời rạc khác thành một `str` duy nhất, [`<str>.join(<iterable>)`][str-join] là lựa chọn tốt hơn:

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
>>> separator = ' ⤴️ under' # Note the leading space, but no trailing space.
>>> separator.join(under_words)
'under ⤴️ undercurrent ⤴️ undersea ⤴️ underpin ⤴️ underdog ⤴️ underlay'

# The separator can be composed different ways, as long as the result is a string.
>>> upper_words = ['upper', 'crust', 'case', 'classmen', 'most', 'cut']
>>> separator = ' 🌟 ' + upper_words[0] # This becomes one string, similar to ' ⤴️ under'.
>>> separator.join(upper_words)
 'upper 🌟 uppercrust 🌟 uppercase 🌟 upperclassmen 🌟 uppermost 🌟 uppercut'
```

Chuỗi hỗ trợ tất cả [các thao tác chung trên dãy][common sequence operations].
Từng mã điểm có thể được duyệt qua trong vòng lặp bằng `for item in <str>`.
Cả chỉ số _và_ phần tử có thể được duyệt qua trong vòng lặp bằng `for index, item in enumerate(<str>)`.

```python

>>> exercise = 'လေ့ကျင့်'

# Note that there are more code points than perceived glyphs or characters.
# Care should be used when iterating over languages that use
# combining characters, or when dealing with emoji.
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

<a id="string-methods"></a>
## Các method của chuỗi

Python cung cấp một bộ [string methods][str-methods] phong phú hỗ trợ tìm kiếm, làm sạch, tách, biến đổi, dịch ký tự và nhiều thao tác khác.
Một số method trong số này sẽ được đề cập ở một bài tập khác.

<a id="formatting"></a>
## Định dạng

Python cũng cung cấp nhiều công cụ để [định dạng][str-formatting] và [tạo mẫu][template-strings] chuỗi, cũng như xử lý văn bản nâng cao hơn thông qua các module [re (biểu thức chính quy — *regular expression*)][re], [difflib (_so sánh dãy_)][difflib], và [textwrap][textwrap].
Để xem bài giới thiệu rất hay về định dạng chuỗi trong Python, bạn có thể đọc [bài viết này trên Real Python][real python string formatting].
Để xem phần giới thiệu về các string method, hãy đọc [Strings and Character Data in Python][strings and characters] trên cùng trang web đó.

<a id="related-types-and-encodings"></a>
## Các kiểu và bảng mã liên quan

Bên cạnh `str` (một dãy _văn bản_), Python còn có các [kiểu dãy nhị phân][binary sequence types] tương ứng được tổng hợp trong mục [dịch vụ dữ liệu nhị phân][binary data services] — bao gồm `bytes` (một dãy _nhị phân_), `bytearray`, và `memoryview` để lưu trữ và xử lý dữ liệu nhị phân hiệu quả.
Ngoài ra, [Streams][streams] cho phép gửi và nhận dữ liệu nhị phân qua kết nối mạng mà không cần dùng callback.

[binary data services]: https://docs.python.org/3/library/binary.html#binaryservices
[binary sequence types]: https://docs.python.org/3/library/stdtypes.html#binaryseq
[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[difflib]: https://docs.python.org/3/library/difflib.html
[joel-on-text]: https://www.joelonsoftware.com/2003/10/08/the-absolute-minimum-every-software-developer-absolutely-positively-must-know-about-unicode-and-character-sets-no-excuses/
[re]: https://docs.python.org/3/library/re.html
[real python string formatting]: https://realpython.com/python-string-formatting/
[str-constructor]: https://docs.python.org/3/library/stdtypes.html#str
[str-formatting]: https://docs.python.org/3/library/string.html#custom-string-formatting
[str-join]: https://docs.python.org/3/library/stdtypes.html#str.join
[str-methods]: https://docs.python.org/3/library/stdtypes.html#string-methods
[str-split]: https://docs.python.org/3/library/stdtypes.html#str.split
[streams]: https://docs.python.org/3/library/asyncio-stream.html#streams
[strings and characters]: https://realpython.com/python-strings/
[template-strings]: https://docs.python.org/3/library/string.html#template-strings
[text sequence]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[textwrap]: https://docs.python.org/3/library/textwrap.html
[unicode code points]: https://stackoverflow.com/questions/27331819/whats-the-difference-between-a-character-a-code-point-a-glyph-and-a-grapheme
[unicode how-to]: https://docs.python.org/3/howto/unicode.html
