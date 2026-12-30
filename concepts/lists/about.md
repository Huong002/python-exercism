<a id="about"></a>
# Giới thiệu

Một [`list`][list] là tập hợp khả biến (*mutable*) gồm các phần tử theo _thứ tự_.
Giống như hầu hết các tập hợp (_xem các kiểu dựng sẵn [`tuple`][tuple], [`dict`][dict] và [`set`][set]_), `list` có thể chứa reference tới bất kỳ (hoặc nhiều) kiểu dữ liệu (*data type*) nào — bao gồm cả những `list` khác.
Giống như mọi [kiểu dãy][sequence type], bạn có thể truy cập các phần tử thông qua chỉ số `0-based index` từ bên trái và `-1-based index` từ bên phải.
Bạn có thể sao chép toàn bộ hoặc một phần `list` thông qua [ký pháp slice][slice notation] hoặc `<list>.copy()`.


`list` hỗ trợ cả các thao tác dãy [phổ biến][common sequence operations] lẫn [khả biến][mutable sequence operations] như `min()`/`max()`, `<list>.index()`, `.append()` và `.reverse()`.
Bạn có thể lặp qua các phần tử của `list` bằng cấu trúc `for item in <list>`.
Bạn có thể dùng `for index, item in enumerate(<list>)` khi cần cả chỉ mục lẫn giá trị của phần tử.


`list` được cài đặt dưới dạng [mảng động][dynamic array] — tương tự kiểu [`Arraylist`][arraylist] của Java, và thường được dùng nhất để lưu các nhóm dữ liệu tương đồng (_chuỗi, số, tập hợp v.v._) có độ dài không xác định trước (_số lượng phần tử có thể tuỳ ý mở rộng hoặc thu gọn_).


Việc truy cập phần tử, kiểm tra sự tồn tại bằng `in`, hoặc thêm phần tử vào phía "bên phải" (cuối) của `list` đều rất hiệu quả.
Việc thêm vào đầu (_chèn vào phía "bên trái"_) hoặc chèn vào giữa một `list` kém hiệu quả hơn _nhiều_ vì các thao tác đó đòi hỏi phải dịch chuyển các phần tử để giữ đúng thứ tự.
Để tìm một cấu trúc dữ liệu tương tự hỗ trợ `appends`/`pops` tiết kiệm bộ nhớ từ cả hai đầu, hãy xem [`collections.deque`][deque], vốn có hiệu năng xấp xỉ O(1) theo cả hai hướng.


Vì `list` có tính khả biến và có thể chứa reference tới các đối tượng Python tuỳ ý, chúng cũng chiếm nhiều không gian bộ nhớ hơn một [`array.array`][array.array] hoặc một [`tuple`][tuple] (_vốn bất biến (*immutable*)_) có cùng độ dài hiển nhiên.
Dù vậy, `list` vẫn là một cấu trúc dữ liệu cực kỳ linh hoạt và hữu ích, đồng thời nhiều method và thao tác dựng sẵn trong Python đều trả về kết quả là `list`.


<a id="construction"></a>
## Khởi tạo

Bạn có thể khai báo một `list` dưới dạng giá trị tường minh (_literal_) bằng cặp dấu ngoặc vuông `[]` và dấu phẩy giữa các phần tử:


```python
>>> no_elements = []

>>> no_elements
[]

>>> one_element = ["Guava"]

>>> one_element
['Guava']

>>> elements_separated_with_commas = ["Parrot", "Bird", 334782]

>>> elements_separated_with_commas
['Parrot', 'Bird', 334782]
```

Để mã dễ đọc hơn, bạn có thể xuống dòng khi có nhiều phần tử hoặc các cấu trúc dữ liệu lồng nhau bên trong `list`:


```python
>>> lots_of_entries = [
...    "Rose",
...    "Sunflower",
...    "Poppy",
...    "Pansy",
...    "Tulip",
...    "Fuchsia",
...    "Cyclamen",
...    "Lavender"
... ]

>>> lots_of_entries
['Rose', 'Sunflower', 'Poppy', 'Pansy', 'Tulip', 'Fuchsia', 'Cyclamen', 'Lavender']


# Each data structure is on its own line to help clarify what they are.
>>> nested_data_structures = [
...    {"fish": "gold", "monkey": "brown", "parrot": "grey"},
...    ("fish", "mammal", "bird"),
...    ['water', 'jungle', 'sky']
... ]

>>> nested_data_structures
[{'fish': 'gold', 'monkey': 'brown', 'parrot': 'grey'}, ('fish', 'mammal', 'bird'), ['water', 'jungle', 'sky']]
```

Hàm khởi tạo `list()` có thể được gọi không có đối số (*argument*) hoặc truyền vào một đối tượng khả lặp (*iterable*).
Hàm khởi tạo sẽ duyệt lần lượt qua các phần tử trong `iterable` và thêm chúng vào `list` theo đúng thứ tự:


```python
>>> no_elements = list()
>>> no_elements
[]

# The tuple is unpacked and each element is added.
>>> multiple_elements_from_tuple = list(("Parrot", "Bird", 334782))

>>> multiple_elements_from_tuple
['Parrot', 'Bird', 334782]

# The set is unpacked and each element is added.
>>> multiple_elements_from_set = list({2, 3, 5, 7, 11})

>>> multiple_elements_from_set
[2, 3, 5, 7, 11]
```

Kết quả khi dùng hàm khởi tạo `list()` với một chuỗi hoặc một `dict` có thể khiến bạn bất ngờ:

```python
# String elements (Unicode code points) are iterated through and added *individually*.
>>> multiple_elements_string = list("Timbuktu")

>>> multiple_elements_string
['T', 'i', 'm', 'b', 'u', 'k', 't', 'u']

# Unicode separators and positioning code points are also added *individually*.
>>> multiple_code_points_string = list('अभ्यास')

>>> multiple_code_points_string
['अ', 'भ', '्', 'य', 'ा', 'स']

# The iteration default for dictionaries is over the keys, so only key data is inserted into the list.
>>> source_data = {"fish": "gold", "monkey": "brown"}
>>> list(source_data)
['fish', 'monkey']
```

Vì hàm khởi tạo `list()` chỉ nhận các `iterable` (hoặc không nhận gì) làm đối số, các đối tượng **không** khả lặp sẽ ném ra ngoại lệ (*exception*) `TypeError`.
Do đó, việc tạo một `list` gồm một phần tử bằng cú pháp literal sẽ dễ dàng hơn nhiều.

```python
# Numbers are not iterable, and so attempting to create a list with a number passed to the constructor fails.
>>> one_element = list(16)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'int' object is not iterable

# Tuples *are* iterable, so passing a one-element tuple to the constructor does work, but it's awkward
>>> one_element_from_iterable = list((16,))

>>> one_element_from_iterable
[16]
```

<a id="accessing-elements"></a>
## Truy cập phần tử

Bạn có thể truy cập các phần tử bên trong `list` (_cũng như phần tử trong các kiểu dãy khác như [`str`][string] & [`tuple`][tuple]_) bằng _ký pháp ngoặc vuông_.
Chỉ mục có thể tính từ **`left`** (trái) --> **`right`** (phải) (_bắt đầu từ 0_) hoặc từ **`right`** --> **`left`** (_bắt đầu từ -1_).


<table>
<tr>
  <td style="vertical-align: top"> chỉ mục từ trái ⟹<br><br><br><br><br><br><br></td><td style="vertical-align: middle">

|  0<br>👇🏾 	|  1<br>👇🏾 	|  2<br>👇🏾 	|  3<br>👇🏾 	|  4<br>👇🏾 	|  5<br>👇🏾 	|
|:--------:	|:--------:	|:--------:	|:--------:	|:--------:	|:--------:	|
|     P    	|     y    	|     t    	|     h    	|     o    	|     n    	|
| 👆🏾<br>-6 	| 👆🏾<br>-5 	| 👆🏾<br>-4 	| 👆🏾<br>-3 	| 👆🏾<br>-2 	| 👆🏾<br>-1 	|
</td><td style="vertical-align: bottom"><br><br><br><br><br>⟸ chỉ mục từ phải</td>
</tr>
</table>


```python
>>> breakfast_foods = ["Oatmeal", "Fruit Salad", "Eggs", "Toast"]

# Oatmeal is at index 0 or index -4.
>>> breakfast_foods[0]
'Oatmeal'

>>> breakfast_foods[-4]
'Oatmeal'

# Eggs are at index -2 or 2
>>> breakfast_foods[-2]
'Eggs'

>>> breakfast_foods[2]
'Eggs'

# Toast is at -1
>>> breakfast_foods[-1]
'Toast'
```

Bạn có thể truy cập một phần của `list` bằng _ký pháp slice_ (`<list>[<start>:<stop>]`).
Một _slice_ được định nghĩa là dãy phần tử tại vị trí `index`, sao cho `start <= index < stop`.
[_Slicing_][slice notation] trả về một bản sao của các phần tử được tách và không làm thay đổi `list` gốc.

Bạn cũng có thể dùng tham số (*parameter*) `step` trong `slice` (`<list>[<start>:<stop>:<step>]`) để "bỏ qua" hoặc lọc các phần tử trả về (_ví dụ: `step` bằng 2 sẽ chọn cách một phần tử trong đoạn đó_):

```python
>>> colors = ["Red", "Purple", "Green", "Yellow", "Orange", "Pink", "Blue", "Grey"]

# If there is no step parameter, the step is assumed to be 1.
>>> middle_colors = colors[2:6]

>>> middle_colors
['Green', 'Yellow', 'Orange', 'Pink']

# If the start or stop parameters are omitted, the slice will
# start at index zero, and will stop at the end of the list.
>>> primary_colors = colors[::3]

>>> primary_colors
['Red', 'Yellow', 'Blue']
```


<a id="working-with-lists"></a>
## Làm việc với list

`list` cung cấp một [_iterator_][iterator], và có thể được duyệt qua bằng vòng lặp theo cách tương tự các _kiểu dãy_ khác, sử dụng `for item in <list>` hoặc `for index, item in enumerate(<list>)`:

```python
# Make a list, and then loop through it to print out the elements
>>> colors = ["Orange", "Green", "Grey", "Blue"]
>>> for item in colors:
...     print(item)

Orange
Green
Grey
Blue


# Print the same list, but with the indexes of the colors included
>>> colors = ["Orange", "Green", "Grey", "Blue"]
>>> for index, item in enumerate(colors):
...     print(item, ":", index)

Orange : 0
Green : 1
Grey : 2
Blue : 3


# Start with a list of numbers and then loop through and print out their cubes.
>>> numbers_to_cube = [5, 13, 12, 16]
>>> for number in numbers_to_cube:
...     print(number**3)

125
2197
1728
4096
```

Một cách phổ biến để tạo ra một `list` gồm các giá trị là dùng `<list>.append()` bên trong một vòng lặp:

```python
>>> cubes_to_1000 = []
>>> for number in range(11):
...    cubes_to_1000.append(number**3)

>>> cubes_to_1000
[0, 1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]
```

Bạn cũng có thể kết hợp các `list` bằng nhiều kỹ thuật khác nhau:

```python
# Using the plus + operator unpacks each list and creates a new list, but it is not efficient.
>>> new_via_concatenate = ["George", 5] + ["cat", "Tabby"]

>>> new_via_concatenate
['George', 5, 'cat', 'Tabby']

# Likewise, using the multiplication operator * is the equivalent of using + n times.
>>> first_group = ["cat", "dog", "elephant"]
>>> multiplied_group = first_group * 3

>>> multiplied_group
['cat', 'dog', 'elephant', 'cat', 'dog', 'elephant', 'cat', 'dog', 'elephant']

# Another method for combining 2 lists is to use slice assignment or a loop-append.
# This assigns the second list to index 0 in the first list.
>>> first_one = ["cat", "Tabby"]
>>> second_one = ["George", 5]
>>> first_one[0:0] = second_one

>>> first_one
['George', 5, 'cat', 'Tabby']

# This loops through the first list and appends its items to the end of the second list.
>>> first_one = ["cat", "Tabby"]
>>> second_one = ["George", 5]

>>> for item in first_one:
...      second_one.append(item)

>>> second_one
['George', 5, 'cat', 'Tabby']
```


<a id="some-cautions"></a>
## Một số lưu ý

Hãy nhớ rằng biến trong Python là các _nhãn_ trỏ tới các _đối tượng nền bên dưới_.
`lists` bổ sung thêm một tầng nữa vì chúng là các _đối tượng chứa_ (*container*) — chúng giữ các _reference_ tới những phần tử được gom lại bên trong.
Điều này có thể dẫn đến nhiều vấn đề tiềm ẩn khi làm việc với `list` nếu không được xử lý đúng cách.


<a id="assigning-more-than-one-variable-name"></a>
### Gán nhiều tên biến

Việc gán một đối tượng `list` cho một _tên_ biến mới **không sao chép đối tượng `list` lẫn các phần tử của nó**.
Bất kỳ thay đổi nào thực hiện trên các phần tử của `list` thông qua tên _mới_ đều sẽ _ảnh hưởng tới bản gốc_.


Tạo một `shallow_copy` thông qua `list.copy()` hoặc `slice` sẽ tránh được sự phức tạp về tham chiếu ở tầng đầu tiên này.
Một `shallow_copy` sẽ tạo ra đối tượng `list` mới, nhưng **sẽ không** tạo đối tượng mới cho các _phần tử_ chứa bên trong.
Loại bản sao này thường đủ để bạn thêm hoặc xoá phần tử ở hai đối tượng `list` một cách độc lập, và về thực chất là có hai `list` "riêng biệt".


```python
>>> actual_names = ["Tony", "Natasha", "Thor", "Bruce"]

# Assigning a new variable name does not make a copy of the container or its data.
>>> same_list = actual_names

#  Altering the list via the new name is the same as altering the list via the old name.
>>> same_list.append("Clarke")
["Tony", "Natasha", "Thor", "Bruce", "Clarke"]

>>> actual_names
["Tony", "Natasha", "Thor", "Bruce", "Clarke"]

#  Likewise, altering the data in the list via the original name will also alter the data under the new name.
>>> actual_names[0] = "Wanda"
['Wanda', 'Natasha', 'Thor', 'Bruce', 'Clarke']

# If you copy the list, there will be two separate list objects which can be changed independently.
>>> copied_list = actual_names.copy()
>>> copied_list[0] = "Tony"

>>> actual_names
['Wanda', 'Natasha', 'Thor', 'Bruce', 'Clarke']

>>> copied_list
["Tony", "Natasha", "Thor", "Bruce", "Clarke"]
```


Sự phức tạp về tham chiếu này càng trở nên rõ rệt khi làm việc với `list` lồng nhau hoặc nhân bội (_các ví dụ dưới đây lấy từ bài viết blog xuất sắc năm 2013 của [`Ned Batchelder`][ned batchelder]: [Names and values: making a game board][names and values]_):

```python
from pprint import pprint

# This will produce a game grid that is 8x8, pre-populated with zeros.
>>> game_grid = [[0]*8]*8

>>> pprint(game_grid)
[[0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0]]

# An attempt to put a "X" in the bottom right corner.
>>> game_grid[7][7] = "X"

# This attempt doesn't work because all the rows are referencing the same underlying list object.
>>> pprint(game_grid)
[[0, 0, 0, 0, 0, 0, 0, 'X'],
 [0, 0, 0, 0, 0, 0, 0, 'X'],
 [0, 0, 0, 0, 0, 0, 0, 'X'],
 [0, 0, 0, 0, 0, 0, 0, 'X'],
 [0, 0, 0, 0, 0, 0, 0, 'X'],
 [0, 0, 0, 0, 0, 0, 0, 'X'],
 [0, 0, 0, 0, 0, 0, 0, 'X'],
 [0, 0, 0, 0, 0, 0, 0, 'X']]
```

Nhưng trong hoàn cảnh này, một `shallow_copy` là đủ để đạt được hành vi mà chúng ta mong muốn:

```python
from pprint import pprint

# This loop will safely produce a game grid that is 8x8, pre-populated with zeros
>>> game_grid = []
>>> filled_row = [0] * 8
>>> for row in range(8):
...    game_grid.append(filled_row.copy()) # This is making a new shallow copy of the inner list object each iteration.

>>> pprint(game_grid)
[[0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0]]

# An attempt to put a "X" in the bottom right corner.
>>> game_grid[7][7] = "X"

# The game grid now works the way we expect it to!
>>> pprint(game_grid)
[[0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 'X']]
```

Như đã đề cập trước đó, `list` là các container chứa _reference_, nên còn có một tầng phức tạp tiềm ẩn thứ hai.
Nếu một `list` chứa biến, đối tượng hoặc cấu trúc dữ liệu lồng nhau, các reference tầng thứ hai đó **sẽ không được sao chép** qua `shallow_copy` hay `slice`.
Do đó, việc thay đổi các đối tượng nền bên dưới sẽ ảnh hưởng tới _mọi_ bản sao, vì mỗi đối tượng `list` chỉ chứa _reference trỏ tới_ các phần tử bên trong.

```python
from pprint import pprint

>>> pprint(game_grid)
[[0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 'X']]

# We'd like a new board, so we make a shallow copy.
>>> new_game_grid = game_grid.copy()

# But a shallow copy doesn't copy the contained references or objects.
>>> new_game_grid[0][0] = 'X'

# So changing the items in the copy also changes the originals items.
>>>  pprint(game_grid)
[['X', 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 0],
 [0, 0, 0, 0, 0, 0, 0, 'X']]
```

<a id="related-data-types"></a>
## Các kiểu dữ liệu liên quan

`list` thường được dùng làm _stack_ và _queue_ — mặc dù cách cài đặt bên dưới khiến việc thêm vào đầu và chèn vào giữa chậm.
Module [collections][collections] cung cấp biến thể [deque][deque] được tối ưu cho thao tác thêm và lấy nhanh từ cả hai đầu, cài đặt dưới dạng [danh sách liên kết đôi][doubly linked list].
Các `list` lồng nhau cũng được dùng để mô hình hoá các _ma trận_ nhỏ — mặc dù các thư viện [Numpy][numpy] và [Pandas][pandas] mạnh mẽ hơn nhiều trong việc xử lý hiệu quả dữ liệu ma trận và dữ liệu bảng.
Module `collections` cũng cung cấp kiểu `UserList` có thể tuỳ biến cho các nhu cầu chuyên biệt về `list`.

[array.array]: https://docs.python.org/3/library/array.html
[arraylist]: https://beginnersbook.com/2013/12/java-arraylist/
[collections]: https://docs.python.org/3/library/collections.html
[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[deque]: https://docs.python.org/3/library/collections.html#collections.deque
[dict]: https://docs.python.org/3/library/stdtypes.html#dict
[doubly linked list]: https://en.wikipedia.org/wiki/Doubly_linked_list
[dynamic array]: https://en.wikipedia.org/wiki/Dynamic_array
[iterator]: https://docs.python.org/3/glossary.html#term-iterator
[list]: https://docs.python.org/3/library/stdtypes.html#list
[mutable sequence operations]: https://docs.python.org/3/library/stdtypes.html#typesseq-mutable
[names and values]: https://nedbatchelder.com/blog/201308/names_and_values_making_a_game_board.html
[ned batchelder]: https://nedbatchelder.com/
[numpy]: https://numpy.org/
[pandas]: https://pandas.pydata.org/
[sequence type]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[set]: https://docs.python.org/3/library/stdtypes.html#set
[slice notation]: https://docs.python.org/3/reference/expressions.html#slicings
[string]: https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
