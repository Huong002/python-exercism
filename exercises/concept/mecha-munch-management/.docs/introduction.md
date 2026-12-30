# Các method của dictionary trong Python

Lớp `dict` trong Python cung cấp rất nhiều [method][dict-methods] hữu ích để làm việc với dictionary.
Một vài method đã được giới thiệu trong bài về `dicts`.
Ở đây chúng ta sẽ tìm hiểu thêm một số method khác, cùng với các kỹ thuật duyệt qua và thao tác trên dictionary.

## Dùng `setdefault()` để chèn dữ liệu không gây lỗi

Phần trước về dictionary đã giới thiệu rằng `.get(key, <default value>)` sẽ trả về `value` đang tồn tại hoặc `default value` nếu không tìm thấy `key` trong dictionary, nhờ đó tránh được lỗi `KeyError`.
Cách này rất phù hợp khi bạn không muốn viết thêm mã xử lý lỗi nhưng lại không chắc chắn `key` cần tìm có tồn tại hay không.

Để có một thao tác chèn "an toàn" tương tự (_không phát sinh KeyError_), Python cung cấp method `.setdefault(key, <default value>)`.
`setdefault(key, <default value>)` sẽ trả về `value` nếu `key` có trong dictionary.
Nếu **không** tìm thấy khóa, nó sẽ _chèn_ cặp (`key`, `default value`) vào dictionary và trả về `default value` để bạn sử dụng.

```python
>>> palette_I = {'Grassy Green': '#9bc400', 'Purple Mountains Majesty': '#8076a3', 'Misty Mountain Pink': '#f9c5bd'}

# Looking for the value associated with key "Rock Brown".
# The key does not exist, so it is added with the default value, and the value is returned.
>>> palette_I.setdefault('Rock Brown', '#694605')
'#694605'

# The (key, default value) pair has now been added to the dictionary.
>>> palette_I
{'Grassy Green': '#9bc400', 'Purple Mountains Majesty': '#8076a3', 'Misty Mountain Pink': '#f9c5bd', 'Rock Brown': '#694605'}
```

## Dùng `fromkeys()` để khởi tạo dictionary từ một đối tượng khả lặp

Để nhanh chóng tạo một dictionary với nhiều `keys` và cùng giá trị mặc định, _class method_ [`fromkeys(iterable, <default value>)`][fromkeys] sẽ duyệt qua một đối tượng khả lặp (*iterable*) gồm các `keys` và tạo ra một `dict` mới.
Tất cả `values` đều sẽ được đặt thành `default value` mà bạn cung cấp:

```python
>>> new_dict = dict.fromkeys(['Grassy Green', 'Purple Mountains Majesty', 'Misty Mountain Pink'], 'fill in hex color here')

{'Grassy Green': 'fill in hex color here',
 'Purple Mountains Majesty': 'fill in hex color here',
 'Misty Mountain Pink': 'fill in hex color here'}
```

## Duyệt qua các phần tử trong dictionary bằng view

Các method `.keys()`, `.values()` và `.items()` trả về các [_view khả lặp_][dict-views] của dictionary.

Những view này giúp bạn dễ dàng lặp qua các phần tử mà không làm thay đổi chúng.
Các view cũng có tính _động_ — khi dữ liệu trong dictionary gốc thay đổi, `view object` tương ứng sẽ phản ánh ngay thay đổi đó:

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

# Views are dynamic.  Changing values in the dict changes all of the associated views.
>>> palette_I['Purple Mountains Majesty'] = (128, 118, 163)
>>> palette_I['Deep Red'] = '#932432'

>>> palette_I.values()
dict_values(['#9bc400', (128, 118, 163), '#f9c5bd', '#932432'])

>>> palette_I.keys()
dict_keys(['Grassy Green', 'Purple Mountains Majesty', 'Misty Mountain Pink', 'Deep Red'])

>>> palette_I.items()
dict_items([('Grassy Green', '#9bc400'), ('Purple Mountains Majesty', (128, 118, 163)), ('Misty Mountain Pink', '#f9c5bd'), ('Deep Red', '#932432')])
```

## Tìm hiểu thêm về `.keys()`, `.values()` và `.items()`

Từ Python 3.7+, `dicts` giữ nguyên thứ tự chèn của các phần tử, cho phép duyệt theo kiểu vào trước, ra trước (_`FIFO`_) khi dùng `.keys()`, `.values()` hoặc `.items()`.

Từ Python 3.8+, các view còn có thể _đảo ngược_.
Điều này cho phép duyệt qua khóa, giá trị hoặc các cặp (`key`, `value`) theo thứ tự vào sau, ra trước (`LIFO`) bằng cách dùng `reversed(<dict>.keys())`, `reversed(<dict>.values())` hoặc `reversed(<dict>.items())`:

```python
>>> palette_II = {'Factory Stone Purple': '#7c677f', 'Green Treeline': '#478559', 'Purple baseline': '#161748'}

# Iterating in insertion order (First in, first out)
>>> for item in palette_II.items():
...     print(item)
...
('Factory Stone Purple', '#7c677f')
('Green Treeline', '#478559')
('Purple baseline', '#161748')


# Iterating in the reverse direction. (Last in, first out)
>>> for item in reversed(palette_II.items()):
...    print (item)
...
('Purple baseline', '#161748')
('Green Treeline', '#478559')
('Factory Stone Purple', '#7c677f')
```

## Sắp xếp dictionary

Dictionary không có sẵn method sắp xếp.
Tuy nhiên, bạn có thể sắp xếp một _view_ của `dict` bằng hàm dựng sẵn `sorted()` kết hợp với `dict.items()`.
View đã sắp xếp sau đó có thể được dùng để tạo một dictionary mới.
Tương tự như khi duyệt, thứ tự sắp xếp mặc định là theo các `keys` của dictionary.

```python
# Default ordering for a dictionary is insertion order (First in, first out).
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
```

## Kết hợp dictionary bằng `.update()`

Bạn có thể dùng `<dict_one>.update(<dict_two>)` để _kết hợp_ hai dictionary.
Method này sẽ lấy các cặp (`key`,`value`) của `<dict_two>` và ghi vào `<dict_one>`:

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

Nếu các khóa trong hai dictionary bị _trùng nhau_, `value` trong `dict_one` sẽ bị _ghi đè_ bởi `value` tương ứng từ `dict_two`:

```python
>>> palette_I =   {'Grassy Green': '#9bc400', 'Purple Mountains Majesty': '#8076a3', 'Misty Mountain Pink': '#f9c5bd', 
                   'Factory Stone Purple': '#7c677f', 'Green Treeline': '#478559', 'Purple baseline': '#161748'}
>>> palette_III = {'Grassy Green': (155, 196, 0), 'Purple Mountains Majesty': (128, 118, 163),
                   'Misty Mountain Pink': (249, 197, 189)}
>>> palette_I.update(palette_III)

# Overlapping values in palette_I are replaced with values from palette_III
>>> palette_I
{'Grassy Green': (155, 196, 0),
  'Purple Mountains Majesty': (128, 118, 163), 
  'Misty Mountain Pink': (249, 197, 189), 
  'Factory Stone Purple': '#7c677f', 
  'Green Treeline': '#478559', 'Purple baseline': '#161748'}
```

## Merge hoặc cập nhật dictionary bằng toán tử union (`|` và `|=`)

Python 3.9 giới thiệu một cách khác để merge các `dicts`: toán tử `union`.
`dict_one | dict_two` sẽ tạo ra một **dictionary mới** gồm các cặp (`key`, `value`) của `dict_one` và `dict_two`.
Khi cả hai dictionary có chung khóa, giá trị từ `dict_two` sẽ được ưu tiên.

```python
>>> palette_I = {'Grassy Green': '#9bc400', 'Purple Mountains Majesty': '#8076a3', 'Misty Mountain Pink': '#f9c5bd'}
>>> palette_II = {'Factory Stone Purple': '#7c677f', 'Green Treeline': '#478559', 'Purple baseline': '#161748'}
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

`dict_one |= other` hoạt động tương tự `<dict_one>.update(<other>)`, nhưng trong trường hợp này, `other` có thể là một `dict` hoặc một đối tượng khả lặp chứa các cặp (`key`, `value`):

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

Để xem giải thích chi tiết về dictionary và các method làm việc với chúng, [tài liệu hướng dẫn chính thức][dicts-docs] và [tài liệu tham chiếu thư viện chính thức][mapping-types-dict] là những điểm khởi đầu tuyệt vời.

[Real Python][how-to-dicts] và [Finxter][fi-dict-guide] cũng có các bài viết rất đầy đủ về dictionary trong Python.

[dict-methods]: https://docs.python.org/3/library/stdtypes.html#dict
[dict-views]: https://docs.python.org/3/library/stdtypes.html#dict-views
[dicts-docs]: https://docs.python.org/3/tutorial/datastructures.html#dictionaries
[fi-dict-guide]: https://blog.finxter.com/python-dictionary
[fromkeys]: https://docs.python.org/3/library/stdtypes.html#dict.fromkeys
[how-to-dicts]: https://realpython.com/python-dicts/
[mapping-types-dict]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
