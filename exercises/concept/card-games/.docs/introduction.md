# Giới thiệu

[`list`][list] là một tập hợp khả biến (*mutable*) gồm các phần tử theo _tuần tự_.
Giống như hầu hết các kiểu tập hợp khác (_xem các kiểu dựng sẵn [`tuple`][tuple], [`dict`][dict] và [`set`][set]_), `list` có thể lưu tham chiếu (*reference*) đến bất kỳ (hoặc nhiều) kiểu dữ liệu (*data type*) nào — bao gồm cả những `list` khác.
Giống như mọi [kiểu tuần tự][sequence type], bạn có thể truy cập phần tử qua chỉ số `0-based index` từ trái sang phải và `-1-based index` từ phải sang trái.
Bạn có thể sao chép toàn bộ hoặc một phần `list` bằng [cú pháp slice][slice notation] hoặc `<list>.copy()`.

`list` hỗ trợ cả [các thao tác tuần tự chung][common sequence operations] và [các thao tác tuần tự khả biến][mutable sequence operations] như `min()`/`max()`, `<list>.index()`, `<list>.append()` và `<list>.reverse()`.
Bạn có thể duyệt qua các phần tử của `list` bằng cấu trúc `for item in <list>`.
Khi cần cả chỉ số lẫn giá trị của phần tử, bạn có thể dùng `for index, item in enumerate(<list>)`.

Bên dưới, `lists` được cài đặt dưới dạng [mảng động][dynamic array] — tương tự kiểu [`ArrayList`][arraylist] của Java — và thường được dùng để lưu các nhóm dữ liệu tương đồng (_chuỗi, số, set, v.v._) có độ dài không xác định.
`list` là một cấu trúc dữ liệu cực kỳ linh hoạt và hữu ích, đồng thời nhiều `method` và thao tác dựng sẵn trong Python trả về kết quả là `list`.


## Khởi tạo

Bạn có thể khai báo một `list` dưới dạng _literal_ bằng cặp dấu ngoặc vuông `[]` và dấu phẩy giữa các phần tử:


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

Để dễ đọc hơn, bạn có thể xuống dòng khi có nhiều phần tử hoặc các cấu trúc dữ liệu lồng nhau bên trong một `list`:


```python
>>> lots_of_entries = [
      "Rose",
      "Sunflower",
      "Poppy",
      "Pansy",
      "Tulip",
      "Fuchsia",
      "Cyclamen",
      "Lavender"
   ]
   
>>> lots_of_entries
['Rose', 'Sunflower', 'Poppy', 'Pansy', 'Tulip', 'Fuchsia', 'Cyclamen', 'Lavender']

# Each data structure is on its own line to help clarify what they are.
>>> nested_data_structures = [
      {"fish": "gold", "monkey": "brown", "parrot": "grey"},
      ("fish", "mammal", "bird"),
      ['water', 'jungle', 'sky']
   ]
   
>>> nested_data_structures
[{'fish': 'gold', 'monkey': 'brown', 'parrot': 'grey'}, ('fish', 'mammal', 'bird'), ['water', 'jungle', 'sky']]
```

Hàm tạo `list()` có thể được gọi không truyền gì hoặc truyền vào một đối tượng khả lặp (*iterable*) làm đối số (*argument*).
Hàm tạo sẽ duyệt lần lượt qua các phần tử của `iterable` và thêm chúng vào `list` theo đúng thứ tự:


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

Kết quả khi dùng hàm tạo `list` với một `string` hoặc một `dict` đôi khi có thể khiến bạn bất ngờ:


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

>>> multiple_elements_dict_1 = list(source_data)
['fish', 'monkey']
```

Vì hàm tạo `list()` chỉ nhận các đối tượng khả lặp (hoặc không nhận đối số nào), những đối tượng _không_ khả lặp sẽ gây ra lỗi kiểu dữ liệu.
Do đó, việc tạo một `list` chỉ có một phần tử bằng cách viết literal dễ dàng hơn nhiều.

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

## Truy cập phần tử

Các phần tử bên trong `list` (_cũng như trong các kiểu tuần tự khác như `str` và `tuple`_) có thể được truy cập qua chỉ số `0-based index` và _cú pháp ngoặc vuông_.
Chỉ số có thể đi từ **`left`** --> **`right`** (_bắt đầu từ 0_) hoặc từ **`right`** --> **`left`** (_bắt đầu từ -1_).


<table>
<tr>
  <td style="vertical-align: top"> chỉ số từ trái ⟹<br><br><br><br><br><br><br></td><td style="vertical-align: middle">

|  0<br>👇🏾 	|  1<br>👇🏾 	|  2<br>👇🏾 	|  3<br>👇🏾 	|  4<br>👇🏾 	|  5<br>👇🏾 	|
|:--------:	|:--------:	|:--------:	|:--------:	|:--------:	|:--------:	|
|     P    	|     y    	|     t    	|     h    	|     o    	|     n    	|
| 👆🏾<br>-6 	| 👆🏾<br>-5 	| 👆🏾<br>-4 	| 👆🏾<br>-3 	| 👆🏾<br>-2 	| 👆🏾<br>-1 	|
</td><td style="vertical-align: bottom"><br><br><br><br><br>⟸ chỉ số từ phải</td>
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

Một đoạn các phần tử trong `list` có thể được truy cập bằng _cú pháp `slice`_ (`<list>[start:stop]`).
Một `slice` được định nghĩa là dãy phần tử ở vị trí `index` sao cho `start <= index < stop`.
Thao tác `slicing` trả về một bản sao của các phần tử được tách và không làm thay đổi `list` gốc.


Bạn cũng có thể dùng tham số (*parameter*) `step` theo dạng `[start:stop:step]` để "bỏ qua" hoặc lọc các phần tử trong `list` (_ví dụ, `step` bằng 2 sẽ chọn cách một phần tử trong phạm vi đó_):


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

## Làm việc với `list`

Khi dùng hàm dựng sẵn `sum()` cho một `list`, hàm sẽ trả về tổng tất cả các số trong `list`:

```python
>>> number_list = [1, 2, 3, 4]
>>> sum(number_list)
10
```

Bạn cũng có thể lấy _độ dài_ của một `list` bằng hàm `len()`:

```python
>>> long_list = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]
>>> len(long_list)
10
```

`list` cũng có thể được kết hợp theo nhiều cách khác nhau:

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
```

`list` cung cấp một `iterator`, nên bạn có thể lặp qua từng phần tử tương tự như các _kiểu tuần tự_ khác.

```python
#  Looping through the list and printing out each element.
>>> colors = ["Orange", "Green", "Grey", "Blue"]

>>> for item in colors:
...     print(item)
...
Orange
Green
Grey
Blue
```

_Để hiểu sâu hơn về `loops` và `iterators`, hãy hoàn thành khái niệm `loops`._

[arraylist]: https://beginnersbook.com/2013/12/java-arraylist/
[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[dict]: https://docs.python.org/3/library/stdtypes.html#dict
[dynamic array]: https://en.wikipedia.org/wiki/Dynamic_array
[list]: https://docs.python.org/3/library/stdtypes.html#list
[mutable sequence operations]: https://docs.python.org/3/library/stdtypes.html#typesseq-mutable
[sequence type]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[set]: https://docs.python.org/3/library/stdtypes.html#set
[slice notation]: https://docs.python.org/3/reference/expressions.html#slicings
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
