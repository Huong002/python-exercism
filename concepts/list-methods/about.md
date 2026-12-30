<a id="about"></a>
# Giới thiệu

Một [`list`][list] là tập hợp khả biến (*mutable*) gồm các phần tử theo _thứ tự_.
Giống như hầu hết các tập hợp (_xem các kiểu dựng sẵn [`tuple`][tuple], [`dict`][dict] và [`set`][set]_), `list` có thể chứa reference tới bất kỳ (hoặc nhiều) kiểu dữ liệu (*data type*) nào — bao gồm cả những `list` khác.
Chúng được coi là một [kiểu dãy][sequence type] trong Python, và có thể được sao chép toàn bộ hoặc một phần thông qua [ký pháp slice][slice notation].
Giống như mọi dãy (*sequence*), các phần tử bên trong `lists` có thể được tham chiếu bằng chỉ số `0-based index` từ bên trái, hoặc `-1-based index` từ bên phải.

`list` hỗ trợ cả các thao tác dãy [phổ biến][common sequence operations] lẫn [khả biến][mutable sequence operations] như `min(<list>)`/`max(<list>)`, `<list>.index()`, `<list>.append()` và `<list>.reverse()`.
Bạn có thể lặp qua các phần tử bằng cấu trúc `for item in <list>`, và dùng `for index, item in enumerate(<list>)` khi cần cả phần tử lẫn chỉ mục của phần tử đó.

Python cung cấp nhiều [method][list-methods] hữu ích để làm việc với `list`.

Vì `list` có tính khả biến, các method của `list` sẽ **làm thay đổi đối tượng `list` gốc** được truyền vào.
Nếu bạn không muốn làm thay đổi dữ liệu gốc, bạn cần tạo một `shallow copy` (_tối thiểu_) của `list` gốc thông qua `slice` hoặc `<list>.copy()`.


<a id="adding-items"></a>
## Thêm phần tử

Bạn có thể thêm phần tử vào cuối một `list` hiện có bằng `<list>.append(<item>)`:

```python
>>> numbers = [1, 2, 3]
>>> numbers.append(9)

>>> numbers
[1, 2, 3, 9]
```

Thay vì _thêm vào cuối_, `<list>.insert(<index>, <item>)` thêm phần tử vào một _chỉ mục cụ thể_ bên trong `list`.
`<index>` là chỉ mục của phần tử mà bạn muốn phần tử mới xuất hiện _ngay trước nó_.
`<item>` là phần tử cần chèn.

**Lưu ý**: Nếu `<index>` bằng 0, phần tử sẽ được thêm vào đầu `list`.
Nếu `<index>` lớn hơn chỉ mục cuối cùng trong `list`, phần tử sẽ được thêm vào vị trí cuối cùng — tương đương với việc dùng `<list>.append(<item>)`.

```python
>>> numbers = [1, 2, 3]
>>> numbers.insert(0, -2)

>>> numbers
[-2, 1, 2, 3]

>>> numbers.insert(1, 0)

>>> numbers
[-2, 0, 1, 2, 3]
```

Một đối tượng khả lặp (*iterable*) có thể được _kết hợp_ với một `list` hiện có (nối hai đối tượng lại) bằng `<list>.extend(<iterable>)`.
`<list>.extend(<iterable>)` sẽ _mở gói_ (*unpack*) `iterable` được cung cấp và thêm các phần tử của nó theo đúng thứ tự vào cuối `list` đích.
Nếu dùng `<list>.append(<item>)` trong tình huống này, toàn bộ `iterable` sẽ bị thêm vào như một _**phần tử duy nhất**_.


```python
>>> numbers = [1, 2, 3]
>>> other_numbers = [5, 6, 7]

>>> numbers.extend(other_numbers)

>>> numbers
[1, 2, 3, 5, 6, 7]

>>> numbers.extend([8, 9])

>>> numbers
[1, 2, 3, 5, 6, 7, 8, 9]
```


<a id="removing-items"></a>
## Xoá phần tử

Bạn có thể dùng `<list>.remove(<item>)` để xoá một phần tử khỏi `list`.
`<list>.remove(<item>)` sẽ ném ra ngoại lệ (*exception*) `ValueError` nếu phần tử không có mặt trong `list`.


```python
>>> numbers = [1, 2, 3]
>>> numbers.remove(2)

>>> numbers
[1, 3]

# Trying to remove a value that is not in the list throws a ValueError.
>>> numbers.remove(0)
ValueError: list.remove(x): x not in list
```

Ngoài ra, sử dụng method `<list>.pop(<index>)` sẽ vừa xoá **vừa** `return` phần tử đó để bạn sử dụng.

`<list>.pop(<index>)` nhận một tham số (*parameter*) tuỳ chọn: `index` của phần tử cần xoá và trả về.
Nếu không truyền đối số (*argument*) `<index>` tuỳ chọn này, phần tử cuối cùng của `list` sẽ bị xoá và trả về.
Nếu `<index>` lớn hơn chỉ mục cuối cùng của `list`, một lỗi `IndexError` sẽ được ném ra.


```python
>>> numbers = [1, 2, 3]
>>> numbers.pop(0)
1

>>> numbers
[2, 3]
>>> numbers.pop()
3

>>> numbers
[2]

# This will throw an error because there is only index 0.
>>> numbers.pop(1)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
IndexError: pop index out of range
```

Bạn có thể xoá toàn bộ phần tử khỏi một `list` bằng `<list>.clear()`.
Method này không nhận tham số nào.


```python
>>> numbers = [1, 2, 3]
>>> numbers.clear()

>>> numbers
[]
```


<a id="reversing-and-reordering"></a>
## Đảo ngược và sắp xếp lại

Thứ tự các phần tử trong `list` có thể được đảo ngược _**tại chỗ**_ bằng `<list>.reverse()`.
Thao tác này sẽ làm thay đổi `list` gốc.


```python
>>> numbers = [1, 2, 3]
>>> numbers.reverse()

>>> numbers
[3, 2, 1]
```

Một `list` có thể được sắp xếp lại _**tại chỗ**_ bằng [`<list>.sort()`][sort].
Thứ tự sắp xếp mặc định là _tăng dần_ từ trái sang phải.
Tài liệu chính thức của Python cung cấp [các mẹo và kỹ thuật bổ sung khi sắp xếp][sorting how to].


~~~~exercism/note
Từ năm 2002 đến năm 2022, Python sử dụng nội bộ thuật toán tên là [`Timsort`][timsort] để sắp xếp `list`, nhưng đã chuyển sang [`Powersort`][powersort] từ `Python 3.11` trở đi.
Bạn có thể đọc thêm chi tiết và thảo luận về thay đổi này từ nhóm phát triển cốt lõi của Python tại GitHub [issue 78742][78742].

Để tìm hiểu chi tiết kỹ thuật về thuật toán, hãy xem bài báo của J. Ian Munro và Sebastian Wild: [Nearly-Optimal Mergesorts: Fast, Practical Sorting Methods That Optimally Adapt to Existing Runs][nearly-optimal-mergesorts].

[78742]: https://github.com/python/cpython/issues/78742
[nearly-optimal-mergesorts]: https://arxiv.org/abs/1805.04154
[powersort]: https://www.wild-inter.net/publications/munro-wild-2018
[timsort]: https://en.wikipedia.org/wiki/Timsort
~~~~


```python
>>> names = ["Tony", "Natasha", "Thor", "Bruce"]

# The default sort order is *ascending*.
>>> names.sort()

>>> names
["Bruce", "Natasha", "Thor", "Tony"]
```

Để sắp xếp một `list` theo thứ tự _giảm dần_, hãy truyền đối số `reverse=True` vào method:


```python
>>> names = ["Tony", "Natasha", "Thor", "Bruce"]
>>> names.sort(reverse=True)

>>> names
["Tony", "Thor", "Natasha", "Bruce"]
```


Trong những trường hợp không muốn làm thay đổi `list` gốc, bạn có thể dùng các hàm dựng sẵn [`sorted()`][sorted] và [`reversed()`][reversed].
`sorted(<list>)` sẽ trả về một _bản sao_ đã sắp xếp và nhận các tham số giống như `<list>.sort()`.
`reversed(<list>)` trả về một _iterator_ sinh ra các phần tử của `list` theo thứ tự ngược lại.
`Iterators` sẽ được trình bày chi tiết trong một bài tập khác.


<a id="occurrences-of-an-item-in-a-list"></a>
## Số lần xuất hiện của một phần tử trong list

Bạn có thể tìm số lần xuất hiện của một phần tử trong `list` bằng `<list>.count(<item>)`.
Method này trả về tổng số lần `<item>` xuất hiện như một phần tử trong `list`.


```python
>>> items = [1, 4, 7, 8, 2, 9, 2, 1, 1, 0, 4, 3]

>>> items.count(1)
3
```


<a id="finding-the-index-of-items"></a>
## Tìm chỉ mục của phần tử

`<list>.index(<item>)` sẽ trả về chỉ mục của _lần xuất hiện đầu tiên_ của phần tử được truyền vào.
Nếu không có lần xuất hiện nào, một lỗi `ValueError` sẽ được ném ra.
Việc đánh chỉ mục là `0-based` từ bên trái, nghĩa là vị trí của phần tử đầu tiên là chỉ mục `0`.
Python cũng hỗ trợ đánh chỉ mục từ bên phải, bắt đầu với chỉ mục `-1`.


```python
>>> items = [7, 4, 1, 0, 2, 5]
>>> items.index(4)
1

>>> items.index(10)
ValueError: 10 is not in list
```

Truyền thêm hai chỉ mục `start` và `end` sẽ giới hạn phạm vi tìm kiếm trong một phần cụ thể của `list`:


```python
>>> names = ["Tina", "Leo", "Thomas", "Tina", "Emily", "Justin"]
>>> names.index("Tina")
0

>>> names.index("Tina", 2, 5)
3
```

Nếu không cần vị trí chính xác của phần tử, toán tử dựng sẵn `in` sẽ hiệu quả hơn để kiểm tra xem phần tử có thuộc `list` hay không.


```python
>>> names = ["Tina", "Leo", "Thomas", "Tina", "Emily", "Justin"]

>>> "Thomas" in names
True
```


<a id="making-copies"></a>
## Tạo bản sao

Hãy nhớ rằng biến trong Python là các tên trỏ tới những đối tượng nền bên dưới.
Tên có thể được gắn hoặc gắn lại với các đối tượng khác nhau trong suốt vòng đời của chương trình.
Việc gán một đối tượng `list` cho một _**tên**_ biến mới không sao chép đối tượng đó hay bất kỳ dữ liệu nào mà nó tham chiếu.
Cả tên mới và tên cũ đều sẽ trỏ tới cùng một đối tượng `list`.
Ngoài ra, `list` là một kiểu đối tượng _chứa_ (*container*) — để tiết kiệm bộ nhớ, các container chỉ giữ _reference_ tới các phần tử thành viên, chứ không giữ trực tiếp chính các phần tử đó.
Kiểu "tối ưu hoá" này có thể gây ra những hệ quả ngoài ý muốn nếu không cẩn thận.

`<list>.copy()` sẽ tạo ra một đối tượng `list` mới, nhưng **sẽ không** tạo đối tượng mới cho các _phần tử_ mà `list` tham chiếu — bản sao này là bản sao "nông" (*shallow*).
Một `shallow copy` thường là đủ khi bạn muốn thêm hoặc xoá phần tử ở một trong hai đối tượng `list` mà không làm ảnh hưởng đến `list` còn lại.
Nhưng nếu có bất kỳ khả năng nào khiến các _phần tử nền bên dưới_ của một `list` vô tình bị thay đổi (_từ đó làm thay đổi tất cả các bản sao nông liên quan_), bạn nên dùng [`copy.deepcopy()`][deepcopy] trong module `copy` để tạo một bản sao hoàn chỉnh hay bản sao "sâu" (*deep*) cho **tất cả** các reference và đối tượng.

Để xem giải thích chi tiết về tên, giá trị, `list` và hành vi của `list` lồng nhau, hãy tham khảo bài viết blog rất hay của [Ned Batchelder][ned batchelder] — [Names and values: making a game board][names and values].
Bài viết [Shallow vs Deep Copying of Python Objects][shallow vs deep] cũng cung cấp cái nhìn tổng quan rất tốt về các điểm cần lưu ý khi sao chép.


[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[deepcopy]: https://docs.python.org/3/library/copy.html
[dict]: https://docs.python.org/3/library/stdtypes.html#dict
[list-methods]: https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
[list]: https://docs.python.org/3/library/stdtypes.html#list
[mutable sequence operations]: https://docs.python.org/3/library/stdtypes.html#typesseq-mutable
[names and values]: https://nedbatchelder.com/blog/201308/names_and_values_making_a_game_board.html
[ned batchelder]: https://nedbatchelder.com/
[reversed]: https://docs.python.org/3/library/functions.html#reversed
[sequence type]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[set]: https://docs.python.org/3/library/stdtypes.html#set
[shallow vs deep]: https://realpython.com/copying-python-objects/
[slice notation]: https://docs.python.org/3/reference/expressions.html#slicings
[sort]: https://docs.python.org/3/library/stdtypes.html#list.sort
[sorted]: https://docs.python.org/3/library/functions.html#sorted
[sorting how to]: https://docs.python.org/3/howto/sorting.html
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
