# Hướng dẫn

Bạn đang giúp em gái làm bài tập từ vựng tiếng Anh, vốn khiến em ấy thấy rất nhàm chán.
Lớp của em ấy đang học cách tạo từ mới bằng cách thêm _tiền tố_ (*prefixes*) và _hậu tố_ (*suffixes*).
Cho trước một tập từ, giáo viên yêu cầu biến đổi đúng các từ theo chính tả chuẩn bằng cách thêm tiền tố vào đầu hoặc hậu tố vào cuối.

Bài tập gồm bốn phần, mỗi phần cung cấp một tập văn bản hoặc từ ngữ để bạn xử lý.


## 1. Thêm tiền tố vào một từ

Một trong những tiền tố phổ biến nhất trong tiếng Anh là `un`, mang nghĩa "không".
Trong phần này, em gái bạn cần tạo các từ phủ định bằng cách thêm `un` vào đầu từ.

Hãy cài đặt hàm `add_prefix_un(<word>)` nhận `word` làm tham số (*parameter*) và trả về từ mới có tiền tố `un`:


```python
>>> add_prefix_un("happy")
'unhappy'

>>> add_prefix_un("manageable")
'unmanageable'
```


## 2. Thêm tiền tố vào các nhóm từ

Có thêm bốn tiền tố phổ biến mà lớp em gái bạn đang học:
`en` (_nghĩa là "đưa vào" hoặc "bao phủ bằng"_),
`pre` (_nghĩa là "trước" hoặc "phía trước"_),
`auto` (_nghĩa là "tự" hoặc "cùng"_),
và `inter` (_nghĩa là "giữa" hoặc "trong số"_).

Trong bài tập này, cả lớp tạo các nhóm từ vựng dùng những tiền tố này để dễ học cùng nhau.
Mỗi tiền tố nằm trong một danh sách cùng các từ thường đi kèm với nó.
Học sinh cần áp dụng tiền tố và tạo ra một chuỗi hiển thị tiền tố đã được ghép vào tất cả các từ.

Hãy cài đặt hàm `make_word_groups(<vocab_words>)` nhận `vocab_words` làm tham số có dạng:
`[<prefix>, <word_1>, <word_2> .... <word_n>]`, và trả về một chuỗi đã áp dụng tiền tố cho từng từ theo dạng:
`'<prefix> :: <prefix><word_1> :: <prefix><word_2> :: <prefix><word_n>'`.

Bạn không cần tạo vòng lặp `for` hay `while` để xử lý đầu vào ở đây.
Hãy cân nhắc kỹ xem bạn có thể dùng method chuỗi (và chuỗi phân tách) nào để thay thế.


```python
>>> make_word_groups(['en', 'close', 'joy', 'lighten'])
'en :: enclose :: enjoy :: enlighten'

>>> make_word_groups(['pre', 'serve', 'dispose', 'position'])
'pre :: preserve :: predispose :: preposition'

>> make_word_groups(['auto', 'didactic', 'graph', 'mate'])
'auto :: autodidactic :: autograph :: automate'

>>> make_word_groups(['inter', 'twine', 'connected', 'dependent'])
'inter :: intertwine :: interconnected :: interdependent'
```


## 3. Xoá hậu tố khỏi một từ

`ness` là một hậu tố phổ biến mang nghĩa _"trạng thái của việc"_.
Trong phần này, em gái bạn cần tìm từ gốc ban đầu bằng cách xoá hậu tố `ness`.
Nhưng tất nhiên có một quy tắc chính tả rắc rối: nếu từ gốc ban đầu kết thúc bằng một phụ âm theo sau là chữ "y", thì "y" đã được đổi thành "i".
Khi xoá "ness", bạn cần khôi phục lại chữ "y" cho những từ gốc đó, ví dụ: `happiness` --> `happi` --> `happy`.

Hãy cài đặt hàm `remove_suffix_ness(<word>)` nhận vào một `word` và trả về từ gốc không còn hậu tố `ness`.


```python
>>> remove_suffix_ness("heaviness")
'heavy'

>>> remove_suffix_ness("sadness")
'sad'
```

## 4. Trích xuất và chuyển đổi một từ

Hậu tố thường được dùng để thay đổi từ loại của một từ.
Một cách làm phổ biến trong tiếng Anh là "động từ hoá" — biến tính từ _thành_ động từ bằng cách thêm hậu tố `en`.

Trong nhiệm vụ này, em gái bạn sẽ luyện tập "động từ hoá" từ bằng cách trích xuất một tính từ từ câu và biến nó thành động từ.
May mắn là tất cả các từ cần chuyển đổi ở đây đều là từ "có quy tắc" — chúng không cần đổi chính tả khi thêm hậu tố.

Hãy cài đặt hàm `adjective_to_verb(<sentence>, <index>)` nhận hai tham số.
`sentence` là câu chứa từ vựng cần xử lý, còn `index` là vị trí của từ đó sau khi câu được tách ra.
Hàm cần trả về tính từ đã trích xuất dưới dạng động từ.


```python
>>> adjective_to_verb('I need to make that bright.', -1 )
'brighten'

>>> adjective_to_verb('It got dark as the sun set.', 2)
'darken'
```
