# Các method của Dictionary trong Python

Lớp `dict` trong Python cung cấp nhiều [method][dict-methods] hữu ích để làm việc với dictionary.
Một số method đã được giới thiệu trong concept về `dict`.
Ở đây chúng ta tìm hiểu thêm một vài method nữa, cùng với các kỹ thuật duyệt và thao tác trên dictionary.

- `<dict>.setdefault()` tự động thêm key mà không phát sinh KeyError.
- `<dict>.fromkeys(<iterable>, <default value>)` tạo một `dict` mới từ một đối tượng khả lặp (*iterable*).
- `<dict>.keys()`, `<dict>.values()`, và `<dict>.items()` cung cấp các iterator tiện lợi.
- `sorted(<dict>.items())` có thể dễ dàng sắp xếp lại các phần tử trong một `dict`.
- `<dict_one>.update(<dict_two>)` cập nhật một `dict` với các giá trị trùng key từ một `dict` khác.
- `<dict> | <other_dict>` và `<dict> |= <other_dict>` gộp hoặc cập nhật hai `dict` thông qua toán tử.
- `reversed(<dict>.keys())`, `reversed(<dict>.values())`, hoặc `reversed(<dict>.items())` tạo ra các view _đảo ngược_.
- `<dict>.popitem()` xoá và trả về một cặp `key`, `value`.


## `setdefault()` để chèn không gây lỗi

Concept về dictionary trước đó đã đề cập rằng `<dict>.get(<key>, <default value>)` trả về `value` hiện có hoặc `default value` nếu không tìm thấy `key` trong dictionary, qua đó tránh được `KeyError`.
Cách này rất phù hợp khi bạn không muốn viết thêm logic xử lý lỗi nhưng lại không chắc `key` cần tìm có tồn tại hay không.

Để thực hiện thao tác chèn "an toàn" tương tự (_không gây `KeyError`_), Python cung cấp method `<dict>.setdefault(<key>, <default value>)`.
`<dict>.setdefault(<key>, <default value>)` sẽ trả về `value` nếu `key` có mặt trong dictionary.
Nếu **không** tìm thấy key, nó sẽ _chèn_ cặp (`key`, `default value`) và trả về `default value` để sử dụng.


```python
>>> palette_I = {'Grassy Green': '#9bc400', 'Purple Mountains Majesty': '#8076a3', 'Misty Mountain Pink': '#f9c5bd'}

# Looking for the value associated with key "Rock Brown".The key does not exist, 
# so it is added with the default value, and the value is returned.
>>> palette.setdefault('Rock Brown', '#694605')
'#694605'

# The (key, default value) pair has now been added to the dictionary.
>>> palette_I
{'Grassy Green': '#9bc400', 'Purple Mountains Majesty': '#8076a3', 'Misty Mountain Pink': '#f9c5bd', 'Rock Brown': '#694605'}
```

## `fromkeys()` để tạo dictionary từ một iterable

Để nhanh chóng tạo một dictionary với nhiều `keys` và giá trị mặc định, _class method_ [`fromkeys(<iterable>, <default value>)`][fromkeys] sẽ duyệt qua một iterable chứa các `keys` và tạo ra một `dict` mới.
Tất cả `values` sẽ được gán bằng `default value` đã truyền vào:

```python
>>> new_dict = dict.fromkeys(['Grassy Green', 'Purple Mountains Majesty', 'Misty Mountain Pink'], 'fill in hex color here')

{'Grassy Green': 'fill in hex color here',
 'Purple Mountains Majesty': 'fill in hex color here',
 'Misty Mountain Pink': 'fill in hex color here'}
```

## Xoá và trả về một cặp (key, value) với `.popitem()`

`.popitem()` xoá và trả về một cặp (`key`, `value`) từ dictionary.
Các cặp được trả về theo thứ tự vào sau ra trước (`LIFO`).
Nếu dictionary rỗng, việc gọi `popitem()` sẽ phát sinh ngoại lệ (*exception*) `KeyError`:

```python
>>> palette_I = {'Grassy Green': '#9bc400', 
                 'Purple Mountains Majesty': '#8076a3', 
                 'Misty Mountain Pink': '#f9c5bd'}
>>> palette_I.popitem()
('Misty Mountain Pink', '#f9c5bd')

>>> palette_I.popitem()
('Purple Mountains Majesty', '#8076a3')

>>> palette_I.popitem()
('Grassy Green', '#9bc400')

# All (key, value) pairs have been removed.
>>> palette_I.popitem()
Traceback (most recent call last):
  line 1, in <module>
    palette_I.popitem()
KeyError: 'popitem(): dictionary is empty'
```


## Duyệt qua các phần tử trong dictionary bằng view

Các method `.keys()`, `.values()`, và `.items()` trả về các [_view khả lặp_][dict-views] của dictionary.

Các view này cho phép bạn dễ dàng lặp qua các phần tử mà không làm thay đổi chúng.
View cũng có tính _động_ — khi dữ liệu gốc trong dictionary thay đổi, `view object` tương ứng sẽ phản ánh sự thay đổi đó:

```python
>>> palette_I = {'Grassy Green': '#9bc400', 
                 'Purple Mountains Majesty': '#8076a3', 
                 'Misty Mountain Pink': '#f9c5bd'}

# Using .keys() returns a list of keys.
>>> palette_I.keys()
dict_keys(['Grassy Green', 'Purple Mountains Majesty', 'Misty Mountain Pink'])

# Using .values() returns a list of values.
>>> palette_I.values()
dict_values(['#9bc400', '#8076a3', '#f9c5bd'])

# Using .items() returns a list of (key, value) tuples.
>>> palette_I.items()
dict_items([('Grassy Green', '#9bc400'), ('Purple Mountains Majesty', '#8076a3'), ('Misty Mountain Pink', '#f9c5bd')])

# Views are dynamic.  Changing values in the dict 
# changes all of the associated views.
>>> palette_I['Purple Mountains Majesty'] = (128, 118, 163)
>>> palette_I['Deep Red'] = '#932432'

>>> palette_I.values()
dict_values(['#9bc400', (128, 118, 163), '#f9c5bd', '#932432'])

>>> palette_I.keys()
dict_keys(['Grassy Green', 'Purple Mountains Majesty', 'Misty Mountain Pink', 'Deep Red'])

>>> palette_I.items()
dict_items([('Grassy Green', '#9bc400'), ('Purple Mountains Majesty', (128, 118, 163)), ('Misty Mountain Pink', '#f9c5bd'), ('Deep Red', '#932432')])
```

## Tìm hiểu thêm về `.keys()`, `.values()`, và `.items()`

Từ Python 3.7 trở lên, `dicts` bảo toàn thứ tự chèn của các phần tử, cho phép duyệt theo thứ tự vào trước ra trước (_`FIFO`_) khi sử dụng `.keys()`, `.values()`, hoặc `.items()`.

Từ Python 3.8 trở lên, các view còn có thể _đảo ngược_.
Điều này cho phép bạn duyệt qua các key, value hoặc cặp (`key`, `value`) theo thứ tự vào sau ra trước (`LIFO`) bằng cách sử dụng `reversed(<dict>.keys())`, `reversed(<dict>.values())`, hoặc `reversed(<dict>.items())`:

```python
>>> palette_II = {'Factory Stone Purple': '#7c677f', 
                  'Green Treeline': '#478559', 
                  'Purple baseline': '#161748'}
>>> for item in palette_II.items():
...     print(item)
...
('Factory Stone Purple', '#7c677f')
('Green Treeline', '#478559')
('Purple baseline', '#161748')

>>> for item in reversed(palette_II.items()):
...     print(item)
...
('Purple baseline', '#161748')
('Green Treeline', '#478559')
('Factory Stone Purple', '#7c677f')
```

## Kết hợp dictionary với `.update()`

`<dict_one>.update(<dict_two>)` có thể được dùng để _kết hợp_ hai dictionary.
Method này lấy các cặp (`key`,`value`) của `<dict_two>` và ghi chúng vào `<dict_one>`:

```python
>>> palette_I = {'Grassy Green': '#9bc400',
                 'Purple Mountains Majesty': '#8076a3',
                  'Misty Mountain Pink': '#f9c5bd'}
>>> palette_II = {'Factory Stone Purple': '#7c677f',
                  'Green Treeline': '#478559',
                  'Purple Baseline': '#161748'}

>>> palette_I.update(palette_II)

# Note that new items from palette_II are added.
>>> palette_I
{'Grassy Green': '#9bc400', 'Purple Mountains Majesty': '#8076a3', 'Misty Mountain Pink': '#f9c5bd', 'Factory Stone Purple': '#7c677f', 'Green Treeline': '#478559', 'Purple Baseline': '#161748'}
```

Khi key trong hai dictionary _trùng nhau_, `value` trong `dict_one` sẽ bị _ghi đè_ bởi `value` tương ứng từ `dict_two`:

```python
>>> palette_I = {'Grassy Green': '#9bc400', 
                 'Purple Mountains Majesty': '#8076a3', 
                 'Misty Mountain Pink': '#f9c5bd', 
                 'Factory Stone Purple': '#7c677f', 
                 'Green Treeline': '#478559', 
                 'Purple baseline': '#161748'}
                   
>>> palette_III = {'Grassy Green': (155, 196, 0), 
                   'Purple Mountains Majesty': (128, 118, 163),
                   'Misty Mountain Pink': (249, 197, 189)}
>>> palette_I.update(palette_III)

# Overlapping values in palette_I are replaced with 
# values from palette_III
>>> palette_I
{'Grassy Green': (155, 196, 0),
  'Purple Mountains Majesty': (128, 118, 163), 
  'Misty Mountain Pink': (249, 197, 189), 
  'Factory Stone Purple': '#7c677f', 
  'Green Treeline': '#478559', 'Purple baseline': '#161748'}
```

## Gộp hoặc cập nhật dictionary bằng toán tử Union (`|` và `|=`)

Python 3.9 giới thiệu một cách khác để gộp `dicts`: các toán tử `union`.
`dict_one | dict_two` sẽ tạo ra một **dictionary mới** gồm các cặp (`key`, `value`) của `dict_one` và `dict_two`.
Khi cả hai dictionary có chung key, giá trị từ `dict_two` sẽ được ưu tiên.

```python
>>> palette_I = {'Grassy Green': '#9bc400', 
                 'Purple Mountains Majesty': '#8076a3', 
                 'Misty Mountain Pink': '#f9c5bd'}

>>> palette_II = {'Factory Stone Purple': '#7c677f', 
                  'Green Treeline': '#478559', 
                  'Purple baseline': '#161748'}

>>> new_dict = palette_I | palette_II
>>> new_dict
...
{'Grassy Green': '#9bc400',
 'Purple Mountains Majesty': '#8076a3',
 'Misty Mountain Pink': '#f9c5bd',
 'Factory Stone Purple': '#7c677f',
 'Green Treeline': '#478559',
 'Purple baseline': '#161748'}
```

`dict_one |= other` hoạt động tương tự `<dict_one>.update(<other>)`, nhưng trong trường hợp này, `other` có thể là một `dict` hoặc một iterable chứa các cặp (`key`, `value`):

```python
>>> palette_III = {'Grassy Green': (155, 196, 0),
                   'Purple Mountains Majesty': (128, 118, 163),
                   'Misty Mountain Pink': (249, 197, 189)}
>>> new_dict |= palette_III
>>> new_dict
...
{'Grassy Green': (155, 196, 0),
'Purple Mountains Majesty': (128, 118, 163),
'Misty Mountain Pink': (249, 197, 189),
'Factory Stone Purple': '#7c677f',
'Green Treeline': '#478559',
'Purple baseline': '#161748'}
```

## Sắp xếp dictionary

Dictionary không có sẵn method sắp xếp.
Tuy nhiên, bạn có thể sắp xếp một _view_ của `dict` bằng hàm dựng sẵn `sorted()` kết hợp với `.items()`.
View đã sắp xếp sau đó có thể được dùng để tạo một dictionary mới.
Nếu không chỉ định _khoá sắp xếp_, thứ tự mặc định sẽ dựa trên các `keys` của dictionary.

```python
# Default ordering for a dictionary is last in, first out (LIFO).
>>> color_palette = {'Grassy Green': '#9bc400', 
                    'Purple Mountains Majesty': '#8076a3', 
                    'Misty Mountain Pink': '#f9c5bd', 
                    'Factory Stone Purple': '#7c677f', 
                    'Green Treeline': '#478559', 
                    'Purple baseline': '#161748'}
 
 
# The default sort order for a dictionary uses the keys.
>>> sorted_palette = dict(sorted(color_palette.items()))
>>> sorted_palette
{'Factory Stone Purple': '#7c677f',
 'Grassy Green': '#9bc400',
 'Green Treeline': '#478559',
 'Misty Mountain Pink': '#f9c5bd',
 'Purple Mountains Majesty': '#8076a3',
 'Purple baseline': '#161748'}


# A sort key can be provided in the form
# of an anonymous function (lambda). 
>>> value_sorted_palette = dict(sorted(color_palette.items(), key=lambda color: color[1]))
>>> value_sorted_palette
{'Purple baseline': '#161748',
 'Green Treeline': '#478559',
 'Factory Stone Purple': '#7c677f',
 'Purple Mountains Majesty': '#8076a3',
 'Grassy Green': '#9bc400',
 'Misty Mountain Pink': '#f9c5bd'} 
```

## Hoán đổi key và value của dictionary

Việc hoán đổi key và value một cách tin cậy trong dictionary cần chú ý một chút, nhưng có thể thực hiện thông qua một `loop` dùng `dict.items()` hoặc bằng dictionary comprehension.
Để hoán đổi an toàn, cả key và value của `dict` đều phải là _hashable_.

```python
color_reference = {'Purple Mountains Majesty': '#8076a3',
                   'Misty Mountain Pink': '#f9c5bd',
                   'Factory Stone Purple': '#7c677f',
                   'Green Treeline': '#478559',
                   'Purple baseline': '#161748'}

# Creating a new dictionary to hold the swapped entries.
>>> swapped_color_reference = {}

# Iterating through the dictionary, using values as keys.
>>> for key, value in color_reference.items():
...     swapped_color_reference[value] = key

>>> swapped_color_reference
{'#8076a3': 'Purple Mountains Majesty',
 '#f9c5bd': 'Misty Mountain Pink',
 '#7c677f': 'Factory Stone Purple',
 '#478559': 'Green Treeline',
 '#161748': 'Purple baseline'}

 
# A dictionary comprehension can also be used to swap entries.
>>> swapped = {value: key for key, value in
               color_reference.items()}
>>> swapped
{'#8076a3': 'Purple Mountains Majesty',
 '#f9c5bd': 'Misty Mountain Pink',
 '#7c677f': 'Factory Stone Purple',
 '#478559': 'Green Treeline',
 '#161748': 'Purple baseline'}
```

Nếu các giá trị được lưu trong `dict` không phải duy nhất, bạn sẽ cần thêm bước kiểm tra trước khi hoán đổi key và value:

```python
# Things become more complicated if there are duplicates in 
# potential key values.This dict is arranged by hex, RGB, and HSL
# keys, but values repeat.
>>> extended_colors = {'#8076a3': 'Purple Mountains Majesty',
                       (128, 118, 163): 'Purple Mountains Majesty',
                       (21, 28, 0, 36): 'Purple Mountains Majesty',
                       '#f9c5bd': 'Misty Mountain Pink',
                       (249, 197, 189): 'Misty Mountain Pink',
                       (0, 21, 24, 2): 'Misty Mountain Pink',
                       '#7c677f': 'Factory Stone Purple',
                       (124, 103, 127): 'Factory Stone Purple',
                       (2, 19, 0, 50): 'Factory Stone Purple',
                       '#478559': 'Green Treeline',
                       (71, 133, 89): 'Green Treeline',
                       (47, 0, 33, 48): 'Green Treeline'}
                                
# New empty dictionary for holding swapped entries.
>>> consolidated_colors = {}

# Iterating over (key, value) pairs using .items()
>>> for key, value in extended_color_reference.items():
...    if value in consolidated_colors: # <--Check if key has already been created.
...        consolidated_colors[value].append(key)
...    else:
...        consolidated_colors[value] = [key]  # <--Create a value list with the former key in it.

>>> consolidated_colors
{'Purple Mountains Majesty': ['#8076a3', (128, 118, 163), (21, 28, 0, 36)],
 'Misty Mountain Pink': ['#f9c5bd', (249, 197, 189), (0, 21, 24, 2)],
 'Factory Stone Purple': ['#7c677f', (124, 103, 127), (2, 19, 0, 50)],
 'Green Treeline': ['#478559', (71, 133, 89), (47, 0, 33, 48)]}  
```

Để xem giải thích chi tiết về dictionary và các method làm việc với chúng, [hướng dẫn chính thức][dicts-docs] và [tài liệu tham khảo thư viện chính thức][mapping-types-dict] là những điểm bắt đầu tuyệt vời.

[Real Python][how-to-dicts] và [Finxter][fi-dict-guide] cũng có các bài viết rất chi tiết về dictionary trong Python.

Để tìm hiểu thêm về sắp xếp, hãy xem [Sorting HOW TO][sorting-howto] trong tài liệu Python.

[dict-methods]: https://docs.python.org/3/library/stdtypes.html#dict
[dict-views]: https://docs.python.org/3/library/stdtypes.html#dict-views
[dicts-docs]: https://docs.python.org/3/tutorial/datastructures.html#dictionaries
[fi-dict-guide]: https://blog.finxter.com/python-dictionary
[fromkeys]: https://docs.python.org/3/library/stdtypes.html#dict.fromkeys
[how-to-dicts]: https://www.w3schools.com/python/python_dictionaries.asp
[mapping-types-dict]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[sorting-howto]: https://docs.python.org/3/howto/sorting.html
