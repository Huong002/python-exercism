# Unpacking và gán nhiều biến

Unpacking là thao tác trích xuất các phần tử của một tập hợp, chẳng hạn như `list`, `tuple`, hoặc `dict`, thông qua phép lặp.
Các giá trị đã được unpack sau đó có thể được gán cho các biến trong cùng một câu lệnh (*statement*).
Một ví dụ rất phổ biến của hành vi này là `for item in list`, trong đó `item` lần lượt nhận giá trị của từng phần tử trong `list` xuyên suốt vòng lặp.

[Gán nhiều biến][multiple assignment] là khả năng gán nhiều biến cho các giá trị đã unpack chỉ trong một câu lệnh.
Cách làm này giúp mã nguồn ngắn gọn và dễ đọc hơn, bằng cách phân tách các biến cần gán bằng dấu phẩy, chẳng hạn như `first, second, third = (1,2,3)` hoặc `for index, item in enumerate(iterable)`.

Các toán tử đặc biệt `*` và `**` thường được dùng trong ngữ cảnh unpacking.
`*` có thể dùng để kết hợp nhiều `list`/`tuple` thành một `list`/`tuple` duy nhất bằng cách _unpack_ từng phần tử vào một `list`/`tuple` chung mới.
`**` có thể dùng để kết hợp nhiều dictionary thành một dictionary duy nhất bằng cách _unpack_ từng cặp phần tử vào một `dict` chung mới.

Khi toán tử `*` được dùng mà không đi kèm tập hợp, nó sẽ _pack_ nhiều giá trị lại thành một `list`.
Thao tác này thường được dùng trong phép gán nhiều biến để gom toàn bộ các phần tử "còn lại" chưa được gán riêng lẻ vào một biến duy nhất.

Trong Python, người ta cũng thường tận dụng hành vi unpacking/packing này khi sử dụng hoặc định nghĩa các hàm nhận số lượng tuỳ ý các đối số (*argument*) theo vị trí hoặc theo từ khoá.
Bạn sẽ thường thấy các tham số (*parameter*) "đặc biệt" này được định nghĩa dưới dạng `def some_function(*args, **kwargs)` và các đối số "đặc biệt" được sử dụng dưới dạng `some_function(*some_tuple, **some_dict)`.

~~~~exercism/caution
Không nên nhầm lẫn `*<variable_name>` và `**<variable_name>` với `*` và `**`.
Trong khi `*` và `**` lần lượt được dùng cho phép nhân và phép luỹ thừa, thì `*<variable_name>` và `**<variable_name>` lại được dùng làm toán tử packing và unpacking.
~~~~

<a id="multiple-assignment"></a>

## Gán nhiều biến

Trong phép gán nhiều biến, số lượng biến ở phía bên trái toán tử gán (`=`) phải khớp với số lượng giá trị ở phía bên phải.
Để phân tách các giá trị, bạn dùng dấu phẩy `,`:

```python
>>> a, b = 1, 2
>>> a
1
```

Nếu phép gán nhiều biến nhận số lượng biến không khớp với số giá trị được truyền vào, một `ValueError` sẽ được ném ra:

```python
>>> x, y, z = 1, 2

ValueError: too many values to unpack (expected 3, got 2)
```

Gán nhiều biến không bị giới hạn trong một kiểu dữ liệu (*data type*) duy nhất:

```python
>>> x, y, z = 1, "Hello", True
>>> x
1

>>> y
'Hello'

>>> z
True
```

Gán nhiều biến có thể được dùng để hoán đổi phần tử trong `lists`.
Cách làm này khá phổ biến trong các [thuật toán sắp xếp][sorting algorithms].
Ví dụ:

```python
>>> numbers = [1, 2]
>>> numbers[0], numbers[1] = numbers[1], numbers[0]
>>> numbers
[2, 1]
```

Vì `tuples` là bất biến (*immutable*), bạn không thể hoán đổi phần tử bên trong một `tuple`.

<a id="unpacking"></a>

## Unpacking

~~~~exercism/note
Các ví dụ bên dưới sử dụng `lists`, nhưng cùng khái niệm này cũng áp dụng cho `tuples`.
~~~~

Trong Python, bạn có thể [unpack các phần tử của một `list`/`tuple`/`dict`][unpacking] vào các biến riêng biệt.
Vì các giá trị xuất hiện trong `lists`/`tuples` theo một thứ tự cụ thể, chúng sẽ được unpack vào các biến theo đúng thứ tự đó:

```python
>>> fruits = ["apple", "banana", "cherry"]
>>> x, y, z = fruits
>>> x
"apple"
```

Nếu có những giá trị không cần đến, bạn có thể dùng `_` để đánh dấu bỏ qua chúng:

```python
>>> fruits = ["apple", "banana", "cherry"]
>>> _, _, z = fruits
>>> z
"cherry"
```

<a id="deep-unpacking"></a>

### Unpacking lồng nhau

Việc unpack và gán các giá trị từ một `list`/`tuple` nằm bên trong một `list` hoặc `tuple` khác (_còn gọi là lists/tuples lồng nhau_) hoạt động tương tự như unpacking nông, nhưng thường cần thêm dấu ngoặc để làm rõ ngữ cảnh hoặc vị trí của giá trị:

```python
>>> fruits_vegetables = [["apple", "banana"], ["carrot", "potato"]]
>>> [[a, b], [c, d]] = fruits_vegetables
>>> a
"apple"

>>> d
"potato"
```

Bạn cũng có thể unpack sâu chỉ một phần của `list`/`tuple` lồng nhau:

```python
>>> fruits_vegetables = [["apple", "banana"], ["carrot", "potato"]]
>>> [a, [c, d]] = fruits_vegetables
>>> a
["apple", "banana"]

>>> c
"carrot"
```

Nếu thao tác unpacking đặt biến sai vị trí và/hoặc có số lượng giá trị không đúng, bạn sẽ gặp `ValueError`:

```python
>>> fruits_vegetables = [["apple", "banana"], ["carrot", "potato"]]
>>> [[a, b], [d]] = fruits_vegetables

ValueError: too many values to unpack (expected 1)
```

<a id="unpacking-a-listtuple-with-"></a>

### Unpacking một list/tuple với `*`

Khi [unpack một `list`/`tuple`][packing and unpacking], bạn có thể dùng toán tử `*` để giữ lại các giá trị "còn lại".
Cách này rõ ràng hơn so với việc thực hiện slicing trên `list`/`tuple` (_điều mà trong một số tình huống kém dễ đọc hơn_).
Ví dụ, chúng ta có thể trích xuất phần tử đầu tiên và pack các giá trị còn lại vào một `list` mới không chứa phần tử đầu tiên:

```python
>>> fruits = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
>>> x, *last = fruits
>>> x
"apple"

>>> last
["banana", "cherry", "orange", "kiwi", "melon", "mango"]
```

Chúng ta cũng có thể trích xuất các giá trị ở đầu và cuối `list` đồng thời gom tất cả các giá trị ở giữa lại:

```python
>>> fruits = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
>>> x, *middle, y, z = fruits
>>> y
"melon"

>>> middle
["banana", "cherry", "orange", "kiwi"]
```

Chúng ta cũng có thể dùng `*` trong unpacking lồng nhau:

```python
>>> fruits_vegetables = [["apple", "banana", "melon"], ["carrot", "potato", "tomato"]]
>>> [[a, *rest], b] = fruits_vegetables
>>> a
"apple"

>>> rest
["banana", "melon"]
```

<a id="unpacking-a-dictionary"></a>

### Unpacking một dictionary

[Unpacking một dictionary][packing and unpacking] có một chút khác biệt so với unpacking một `list`/`tuple`.
Mặc định, vòng lặp trên dictionary sẽ duyệt qua các **khoá (key)**.
Vì vậy, khi unpack một `dict`, bạn chỉ có thể unpack các **khoá** chứ không phải các **giá trị**:

```python
>>> fruits_inventory = {"apple": 6, "banana": 2, "cherry": 3}
>>> x, y, z = fruits_inventory
>>> x
"apple"
```

Nếu bạn muốn unpack các giá trị, bạn có thể dùng method `<dict>.values()`:

```python
>>> fruits_inventory = {"apple": 6, "banana": 2, "cherry": 3}
>>> x, y, z = fruits_inventory.values()
>>> x
6
```

Nếu cần cả **khoá** lẫn **giá trị**, hãy dùng method [`<dict>.items()`][items].
`<dict>.items()` tạo ra một [khung nhìn khả lặp][view-objects] (*iterable*) chứa các cặp **khoá-giá trị**.
Những cặp này có thể được unpack vào một `tuple`:

```python
>>> fruits_inventory = {"apple": 6, "banana": 2, "cherry": 3}
>>> x, y, z = fruits_inventory.items()
>>> x
("apple", 6)
```

<a id="packing"></a>

## Packing

[Packing][packing and unpacking] là khả năng gom nhiều giá trị vào một `list` rồi gán cho một biến.
Điều này rất hữu ích khi bạn muốn _unpack_ các giá trị, chỉnh sửa chúng, rồi _pack_ kết quả trở lại vào một biến.
Nó cũng cho phép bạn gộp 2 hoặc nhiều `lists`/`tuples`/`dicts` lại với nhau.

<a id="packing-a-listtuple-with-"></a>

### Packing một list/tuple với `*`

Packing một `list`/`tuple` có thể thực hiện bằng toán tử `*`.
Thao tác này sẽ pack tất cả các giá trị vào một `list`/`tuple`.

```python
>>> fruits = ("apple", "banana", "cherry")
>>> more_fruits = ["orange", "kiwi", "melon", "mango"]

# fruits and more_fruits are unpacked and then their elements are packed into combined_fruits
>>> combined_fruits = *fruits, *more_fruits

# If there is no * on to the left of the "=" the result is a tuple
>>> combined_fruits
("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")

# If the * operator is used on the left side of "=" the result is a list.
# Note the trailing comma. 
>>> *combined_fruits_too, = *fruits, *more_fruits
>>> combined_fruits_too
['apple', 'banana', 'cherry', 'orange', 'kiwi', 'melon', 'mango']

# A list literal can be used instead, but might not be as readable.
>>> [*combined_fruits_too] = *fruits, *more_fruits
>>> combined_fruits_too
['apple', 'banana', 'cherry', 'orange', 'kiwi', 'melon', 'mango']
```

Để biết thêm chi tiết về cách sử dụng `*` và `**`, hãy xem [PEP 3132][pep-3132] và [PEP 448][pep-448].

<a id="packing-a-dictionary-with-"></a>

### Packing một dictionary với `**`

Packing một dictionary được thực hiện bằng toán tử `**`.
Thao tác này sẽ pack tất cả các cặp **khoá**-**giá trị** từ một dictionary này vào một dictionary khác, hoặc kết hợp hai dictionary lại với nhau.

```python
>>> fruits_inventory = {"apple": 6, "banana": 2, "cherry": 3}
>>> more_fruits_inventory = {"orange": 4, "kiwi": 1, "melon": 2, "mango": 3}

# fruits_inventory and more_fruits_inventory are unpacked into key-values pairs and combined.
>>> combined_fruits_inventory = {**fruits_inventory, **more_fruits_inventory}

# then the pairs are packed into combined_fruits_inventory
>>> combined_fruits_inventory
{"apple": 6, "banana": 2, "cherry": 3, "orange": 4, "kiwi": 1, "melon": 2, "mango": 3}
```

<a id="usage-of--and--with-functions"></a>

## Cách sử dụng `*` và `**` với hàm

<a id="packing-with-function-parameters"></a>

### Packing với tham số hàm

Khi bạn tạo một hàm chấp nhận số lượng đối số tuỳ ý, bạn có thể dùng [`*args` hoặc `**kwargs`][args and kwargs] trong định nghĩa hàm.
`*args` được dùng để pack số lượng tuỳ ý các đối số theo vị trí (không có từ khoá) và `**kwargs` được dùng để pack số lượng tuỳ ý các đối số theo từ khoá.

Cách sử dụng `*args`:

```python
# This function is defined to take any number of positional arguments

>>> def my_function(*args):
...   print(args)

# Arguments given to the function are packed into a tuple

>>> my_function(1, 2, 3)
(1, 2, 3)

>>> my_function("Hello")
("Hello")

>>> my_function(1, 2, 3, "Hello", "Mars")
(1, 2, 3, "Hello", "Mars")
```

Cách sử dụng `**kwargs`:

```python
# This function is defined to take any number of keyword arguments

>>> def my_function(**kwargs):
...   print(kwargs)

# Arguments given to the function are packed into a dictionary

>>> my_function(a=1, b=2, c=3)
{"a": 1, "b": 2, "c": 3}
```

`*args` và `**kwargs` cũng có thể được dùng kết hợp với nhau:

```python
>>> def my_function(*args, **kwargs):
...   print(sum(args))
...   for key, value in kwargs.items():
...       print(str(key) + " = " + str(value))

>>> my_function(1, 2, 3, a=1, b=2, c=3)
6
a = 1
b = 2
c = 3
```

Bạn cũng có thể viết các tham số trước `*args` để cho phép các đối số theo vị trí cụ thể.
Khi đó, các đối số theo từ khoá riêng lẻ phải xuất hiện trước `**kwargs`.

~~~~exercism/caution
[Các đối số phải được sắp xếp](https://www.python-engineer.com/courses/advancedpython/18-function-arguments/) như sau:

`def my_function(<positional_args>, *args, <key-word_args>, **kwargs)`

Nếu bạn không tuân theo thứ tự này, bạn sẽ gặp lỗi.
~~~~

```python
>>> def my_function(a, b, *args):
...   print(a)
...   print(b)
...   print(args)

>>> my_function(1, 2, 3, 4, 5)
1
2
(3, 4, 5)
```

Viết đối số sai thứ tự sẽ gây ra lỗi:

```python
>>> def my_function(*args, a, b):
...   print(args)

>>>my_function(1, 2, 3, 4, 5)
Traceback (most recent call last):
  File "c:\something.py", line 3, in <module>
    my_function(1, 2, 3, 4, 5)
TypeError: my_function() missing 2 required keyword-only arguments: 'a' and 'b'
```

<a id="unpacking-into-function-calls"></a>

### Unpacking vào lời gọi hàm

Bạn có thể dùng `*` để unpack một `list`/`tuple` các đối số vào lời gọi hàm.
Cách này rất hữu ích cho những hàm không chấp nhận một `iterable`:

```python
>>> def my_function(a, b, c):
...   print(c)
...   print(b)
...   print(a)

numbers = [1, 2, 3]
>>> my_function(*numbers)
3
2
1
```

Sử dụng `*` unpacking với [hàm dựng sẵn `zip()`][zip] là một trường hợp sử dụng phổ biến khác.
Hàm `zip()` nhận nhiều đối tượng khả lặp và trả về một `list` chứa các `tuples` gồm các giá trị từ mỗi `iterable` được nhóm lại:

```python
>>> values = (['x', 'y', 'z'], [1, 2, 3], [True, False, True])
>>> a, *rest = zip(*values)
>>> rest
[('y', 2, False), ('z', 3, True)]
```

[args and kwargs]: https://www.geeksforgeeks.org/args-kwargs-python/
[items]: https://docs.python.org/3/library/stdtypes.html#dict.items
[multiple assignment]: https://www.geeksforgeeks.org/assigning-multiple-variables-in-one-line-in-python/
[packing and unpacking]: https://www.geeksforgeeks.org/packing-and-unpacking-arguments-in-python/
[pep-448]: https://peps.python.org/pep-0448/
[pep-3132]: https://peps.python.org/pep-3132/
[sorting algorithms]: https://realpython.com/sorting-algorithms-python/
[unpacking]: https://www.geeksforgeeks.org/unpacking-arguments-in-python/?ref=rp
[view-objects]: https://docs.python.org/3/library/stdtypes.html#dict-views
[zip]: https://docs.python.org/3/library/functions.html#zip
