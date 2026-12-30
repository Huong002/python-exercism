# Giới thiệu

[`list`][list] là một tập hợp khả biến (*mutable*) gồm các phần tử theo _tuần tự_.
Giống như hầu hết các kiểu tập hợp khác (_xem các kiểu dựng sẵn [`tuple`][tuple], [`dict`][dict] và [`set`][set]_), `list` có thể lưu tham chiếu (*reference*) đến bất kỳ (hoặc nhiều) kiểu dữ liệu (*data type*) nào — bao gồm cả những `list` khác.
Bạn có thể sao chép toàn bộ hoặc một phần `list` bằng [cú pháp slice][slice notation] hoặc `<list>.copy()`.
Giống như mọi [kiểu tuần tự][sequence type], các phần tử trong `lists` được tham chiếu bằng chỉ số `0-based index` từ trái sang phải, hoặc `-1-based index` từ phải sang trái.

`list` hỗ trợ cả [các thao tác tuần tự chung][common sequence operations] lẫn [các thao tác tuần tự khả biến][mutable sequence operations] như `min(<list>)`/`max(<list>)`, `<list>.index()`, `<list>.append()` và `<list>.reverse()`.
Bạn có thể duyệt qua các phần tử bên trong `list` bằng cấu trúc `for item in <list>`.
Khi cần cả chỉ số lẫn giá trị phần tử, bạn có thể dùng `for index, item in enumerate(<list>)`.

Python cũng cung cấp nhiều [`method` của `list`][list-methods] hữu ích để thao tác với `list`.
Dưới đây là một số `list methods` tiêu biểu.


Lưu ý rằng khi bạn thao tác lên một `list` bằng `list-method`, **bạn đang thay đổi trực tiếp** đối tượng (*object*) `list` đã truyền vào.
Nếu không muốn làm thay đổi `list` gốc, bạn cần ít nhất tạo một bản sao nông (`shallow copy`) của nó bằng `slice` hoặc `<list>.copy()`.


## Thêm phần tử

Để thêm một phần tử vào cuối (hay phía "bên phải") của một `list` sẵn có, hãy dùng `<list>.append(<item>)`:

```python
>>> numbers = [1, 2, 3]
>>> numbers.append(9)

>>> numbers
[1, 2, 3, 9]
```

Thay vì _nối vào cuối_, `<list>.insert()` cho phép bạn chèn phần tử vào một _chỉ số cụ thể_ trong `list`.
`method` này nhận 2 tham số (*parameter*):

1. `<index>` nơi bạn muốn chèn phần tử.
2. `<item>` cần chèn.

**Lưu ý**: Nếu `index` được truyền vào là 0, phần tử sẽ được thêm vào đầu ("phía bên trái") của `list`.
Nếu `index` lớn hơn `index` cuối cùng trong `list`, phần tử sẽ được thêm vào vị trí cuối — tương đương với việc dùng `<list>.append(<item>)`.


```python
>>> numbers = [1, 2, 3]
>>> numbers.insert(0, -2)

>>> numbers
[-2, 1, 2, 3]

>>> numbers.insert(1, 0)

>>> numbers
[-2, 0, 1, 2, 3]
```


`<list>.extend(<item>)` có thể dùng để nối các phần tử từ một đối tượng khả lặp (*iterable*) khác (ví dụ như `set`, `tuple`, `str` hoặc `list`) vào `list` hiện có.
Đối tượng khả lặp sẽ được `unpacking` và từng phần tử được nối vào theo thứ tự (_nếu dùng `<list>.append(<item>)` trong trường hợp này thì toàn bộ đối tượng khả lặp sẽ được thêm vào như **một phần tử đơn lẻ**._).


```python
>>> numbers = [1, 2, 3]
>>> other_numbers = [5, 6, 7]

>>> numbers.extend(other_numbers)

>>> numbers
[1, 2, 3, 5, 6, 7]

>>> numbers.extend([8, 9])

>>> numbers
[1, 2, 3, 5, 6, 7, 8, 9]

>>> numbers.append([8,9])

>>> numbers
[1, 2, 3, 5, 6, 7, 8, 9, [8, 9]]
```


## Xoá phần tử

Để xoá một phần tử khỏi `list`, hãy dùng `<list>.remove(<item>)` và truyền phần tử cần xoá làm đối số (*argument*).
`<list>.remove(<item>)` sẽ ném ra `ValueError` nếu phần tử không có trong `list`.


```python
>>> numbers = [1, 2, 3]
>>> numbers.remove(2)

>>> numbers
[1, 3]

# Trying to remove a value that is not in the list throws a ValueError
>>> numbers.remove(0)
ValueError: list.remove(x): x not in list
```


Ngoài ra, bạn có thể dùng `method` `<list>.pop(<index>)` để vừa xoá **vừa** `return` phần tử đó để sử dụng.


`<list>.pop(<index>)` nhận một tham số tuỳ chọn: `index` của phần tử cần xoá và trả về.
Nếu không truyền đối số `index` tuỳ chọn này, phần tử cuối cùng của `list` sẽ bị xoá và được trả về.
Nếu `index` truyền vào lớn hơn `index` của phần tử cuối cùng, ngoại lệ (*exception*) `IndexError` sẽ được ném ra.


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

>>> numbers.pop(1)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
IndexError: pop index out of range
```

Bạn có thể xoá toàn bộ phần tử khỏi `list` bằng `list.clear()`.
`method` này không nhận tham số nào.

```python
>>> numbers = [1, 2, 3]
>>> numbers.clear()

>>> numbers
[]
```

## Đảo ngược và sắp xếp lại

`method` `<list>.reverse()` sẽ đảo ngược thứ tự các phần tử **trực tiếp tại chỗ** (*in-place*).


```python
>>> numbers = [1, 2, 3]
>>> numbers.reverse()

>>> numbers
[3, 2, 1]
```


Một `list` có thể được sắp xếp lại _**trực tiếp tại chỗ**_ nhờ [`<list>.sort()`][sort].
Thứ tự sắp xếp mặc định là _tăng dần_ từ trái sang phải.
Tài liệu Python có cung cấp [nhiều mẹo và kỹ thuật sắp xếp bổ sung][sorting how to].

~~~~exercism/note
Từ năm 2002 đến năm 2022, Python sử dụng nội bộ thuật toán [`Timsort`][timsort] để sắp xếp `list`, nhưng từ `Python 3.11` trở đi đã chuyển sang [`Powersort`][powersort].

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

Nếu muốn sắp xếp _giảm dần_, hãy truyền đối số `reverse=True`:

```python
>>> names = ["Tony", "Natasha", "Thor", "Bruce"]
>>> names.sort(reverse=True)

>>> names
["Tony", "Thor", "Natasha", "Bruce"]
```

Trong trường hợp không muốn làm thay đổi `list` gốc, bạn có thể dùng hàm dựng sẵn [`sorted(<iterable>)`][sorted] để trả về một **bản sao** đã được sắp xếp.


```python
>>> names = ["Tony", "Natasha", "Thor", "Bruce"]

>>> sorted(names)
['Bruce', 'Natasha', 'Thor', 'Tony']
```


## Số lần xuất hiện của một phần tử trong `list`

Bạn có thể đếm số lần xuất hiện của một phần tử trong `list` bằng `list.count(<item>)`.
`method` này nhận `item` cần đếm làm đối số và trả về tổng số lần phần tử đó xuất hiện trong `list`.


```python
>>> items = [1, 4, 7, 8, 2, 9, 2, 1, 1, 0, 4, 3]

>>> items.count(1)
3
```

## Tìm chỉ số của phần tử

`<list>.index(<item>)` trả về số `index` của _lần xuất hiện đầu tiên_ của phần tử được truyền vào.
Nếu không tìm thấy phần tử nào, ngoại lệ `ValueError` sẽ được ném ra.
Nếu không cần biết vị trí chính xác của phần tử, toán tử dựng sẵn `in` sẽ hiệu quả hơn khi kiểm tra xem `list` có chứa một giá trị cho trước hay không.


Chỉ số bắt đầu từ 0 tính từ bên trái, nên vị trí của phần tử "đầu tiên" là `0`.
Chỉ số cũng hoạt động từ bên phải, bắt đầu từ `-1`.


```python
>>> items = [7, 4, 1, 0, 2, 5]

>>> items.index(4)
1

>>> items.index(10)
ValueError: 10 is not in list
```

Bạn cũng có thể truyền thêm chỉ số `start` và `end` để thu hẹp phạm vi tìm kiếm vào một đoạn cụ thể của `list`:

```python
>>> names = ["Tina", "Leo", "Thomas", "Tina", "Emily", "Justin"]

>>> names.index("Tina")
0

>>> names.index("Tina", 2, 5)
3
```

[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[dict]: https://docs.python.org/3/library/stdtypes.html#dict
[list-methods]: https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
[list]: https://docs.python.org/3/library/stdtypes.html#list
[mutable sequence operations]: https://docs.python.org/3/library/stdtypes.html#typesseq-mutable
[sequence type]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[set]: https://docs.python.org/3/library/stdtypes.html#set
[slice notation]: https://docs.python.org/3/reference/expressions.html#slicings
[sort]: https://docs.python.org/3/library/stdtypes.html#list.sort
[sorted]: https://docs.python.org/3/library/functions.html#sorted
[sorting how to]: https://docs.python.org/3/howto/sorting.html
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
