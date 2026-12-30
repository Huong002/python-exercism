# Unpacking và gán nhiều giá trị

Unpacking là thao tác trích xuất các phần tử từ một tập hợp dữ liệu, chẳng hạn như `list`, `tuple` hoặc `dict`, thông qua việc duyệt qua các phần tử đó.
Các giá trị đã được unpack sau đó có thể được gán cho các biến trong cùng một câu lệnh (*statement*), thường được gọi là [gán nhiều giá trị (*multiple assignment*)][multiple assignment].

Hai toán tử đặc biệt `*` và `**` thường được dùng trong ngữ cảnh unpacking và khi gán nhiều giá trị.

~~~~exercism/caution
Không nên nhầm lẫn `*<variable_name>` và `**<variable_name>` với `*` và `**`.
Trong khi `*` và `**` lần lượt được dùng cho phép nhân và phép lũy thừa, `*<variable_name>` và `**<variable_name>` lại được dùng làm toán tử packing và unpacking.
~~~~


## Gán nhiều giá trị

Khi gán nhiều giá trị, số lượng biến ở vế trái của toán tử gán (`=`) phải khớp với số lượng giá trị ở vế phải.
Để phân tách các giá trị, bạn dùng dấu phẩy `,`:

```python
>>> a, b = 1, 2
>>> a
1
```

Nếu số lượng biến không khớp với số giá trị được cung cấp, Python sẽ phát sinh lỗi `ValueError`:

```python
>>> x, y, z = 1, 2

ValueError: too many values to unpack (expected 3, got 2)
```

Gán nhiều giá trị không bị giới hạn trong một kiểu dữ liệu (*data type*) duy nhất:

```python
>>> x, y, z = 1, "Hello", True
>>> x
1

>>> y
'Hello'

>>> z
True
```

Bạn có thể dùng gán nhiều giá trị để hoán đổi các phần tử trong `lists`.
Cách làm này khá phổ biến trong các [thuật toán sắp xếp][sorting algorithms].
Ví dụ:

```python
>>> numbers = [1, 2]
>>> numbers[0], numbers[1] = numbers[1], numbers[0]
>>> numbers
[2, 1]
```

Vì `tuples` là kiểu bất biến (*immutable*), bạn không thể hoán đổi phần tử trong một `tuple`.


## Unpacking

~~~~exercism/note
Các ví dụ bên dưới sử dụng `lists`, nhưng cùng khái niệm này cũng áp dụng cho `tuples`.
~~~~

Trong Python, bạn có thể [unpack các phần tử của `list`/`tuple`/`dictionary`][unpacking] vào các biến riêng biệt.
Do các giá trị nằm trong `lists`/`tuples` theo một thứ tự cụ thể, chúng sẽ được unpack vào các biến theo đúng thứ tự đó:

```python
>>> fruits = ["apple", "banana", "cherry"]
>>> x, y, z = fruits
>>> x
"apple"
```

Nếu có những giá trị không cần dùng tới, bạn có thể dùng `_` để đánh dấu bỏ qua:

```python
>>> fruits = ["apple", "banana", "cherry"]
>>> _, _, z = fruits
>>> z
"cherry"
```


### Unpacking lồng nhau (deep unpacking)

Việc unpack và gán giá trị từ một `list`/`tuple` nằm bên trong một `list` hoặc `tuple` khác (_còn gọi là lists/tuples lồng nhau_) hoạt động tương tự như unpacking thông thường, nhưng thường cần chỉ định rõ cấu trúc để làm rõ ngữ cảnh hoặc vị trí:

```python
>>> fruits_vegetables = [["apple", "banana"], ["carrot", "potato"]]
>>> [[a, b], [c, d]] = fruits_vegetables
>>> a
"apple"

>>> d
"potato"
```

Bạn cũng có thể chỉ unpack sâu một phần của `list`/`tuple` lồng nhau:

```python
>>> fruits_vegetables = [["apple", "banana"], ["carrot", "potato"]]
>>> [a, [c, d]] = fruits_vegetables
>>> a
["apple", "banana"]

>>> c
"carrot"
```

Nếu vị trí biến và/hoặc số lượng giá trị khi unpacking không khớp, bạn sẽ nhận được `ValueError`:

```python
>>> fruits_vegetables = [["apple", "banana"], ["carrot", "potato"]]
>>> [[a, b], [d]] = fruits_vegetables

ValueError: too many values to unpack (expected 1)
```

### Unpacking một list/tuple với `*`

Khi [unpack một `list`/`tuple`][packing and unpacking], bạn có thể dùng toán tử `*` để thu thập các giá trị "còn dư".
Cách này rõ ràng hơn so với slicing `list`/`tuple` (_vốn trong một số tình huống sẽ khó đọc hơn_).
Ví dụ, bạn có thể trích xuất phần tử đầu tiên rồi đưa tất cả các giá trị còn lại vào một `list` mới:

```python
>>> fruits = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
>>> x, *last = fruits
>>> x
"apple"

>>> last
["banana", "cherry", "orange", "kiwi", "melon", "mango"]
```

Chúng ta cũng có thể lấy các giá trị ở đầu và cuối `list`, đồng thời gom tất cả các giá trị ở giữa:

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

### Unpacking một dictionary

[Unpacking một dictionary][packing and unpacking] khác một chút so với unpacking một `list`/`tuple`.
Khi duyệt qua dictionary, Python mặc định duyệt theo **khóa** (keys).
Vì vậy khi unpack một `dict`, bạn chỉ unpack được các **khóa** chứ không phải **giá trị**:

```python
>>> fruits_inventory = {"apple": 6, "banana": 2, "cherry": 3}
>>> x, y, z = fruits_inventory
>>> x
"apple"
```

Nếu muốn unpack các giá trị, bạn có thể dùng method `<dict>.values()`:

```python
>>> fruits_inventory = {"apple": 6, "banana": 2, "cherry": 3}
>>> x, y, z = fruits_inventory.values()
>>> x
6
```

Nếu cần cả **khóa** lẫn **giá trị**, hãy dùng method [`<dict>.items()`][items].
`<dict>.items()` trả về một [view khả lặp][view-objects] chứa các cặp **khóa-giá trị**.
Các cặp này có thể được unpack vào một `tuple`:

```python
>>> fruits_inventory = {"apple": 6, "banana": 2, "cherry": 3}
>>> x, y, z = fruits_inventory.items()
>>> x
("apple", 6)
```

## Packing

[Packing][packing and unpacking] là khả năng gom nhiều giá trị vào một `list` và gán cho một biến.
Điều này hữu ích khi bạn muốn _unpack_ các giá trị, chỉnh sửa chúng, rồi _pack_ kết quả trở lại vào một biến.
Nó cũng giúp bạn dễ dàng thực hiện thao tác merge trên 2 hoặc nhiều `lists`/`tuples`/`dicts`.

### Packing một list/tuple với `*`

Bạn có thể thực hiện packing một `list`/`tuple` bằng toán tử `*`.
Thao tác này sẽ gom tất cả các giá trị vào một `list`/`tuple`.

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
```

Để tìm hiểu thêm về cách dùng `*` ở vế trái, hãy xem [PEP 3132][pep-3132].


### Packing một dictionary với `**`

Packing một dictionary được thực hiện bằng toán tử `**`.
Toán tử này sẽ gom tất cả các cặp **khóa**-**giá trị** từ một dictionary vào dictionary khác, hoặc kết hợp hai dictionary lại với nhau.

```python
>>> fruits_inventory = {"apple": 6, "banana": 2, "cherry": 3}
>>> more_fruits_inventory = {"orange": 4, "kiwi": 1, "melon": 2, "mango": 3}

# fruits_inventory and more_fruits_inventory are unpacked into key-values pairs and combined.
>>> combined_fruits_inventory = {**fruits_inventory, **more_fruits_inventory}

# then the pairs are packed into combined_fruits_inventory
>>> combined_fruits_inventory
{"apple": 6, "banana": 2, "cherry": 3, "orange": 4, "kiwi": 1, "melon": 2, "mango": 3}
```

## Sử dụng `*` và `**` với hàm

### Packing với tham số hàm

Khi tạo một hàm nhận số lượng đối số (*argument*) tùy ý, bạn có thể dùng [`*args` hoặc `**kwargs`][args and kwargs] trong phần định nghĩa hàm.
`*args` được dùng để gom số lượng tùy ý các đối số theo vị trí (_không có từ khóa_) thành một `tuple`, còn `**kwargs` được dùng để gom số lượng tùy ý các đối số theo từ khóa thành một dictionary.

Cách dùng `*args`:

```python
# This function is defined to take any number of positional arguments

>>> def my_function(*args):
...     print(args)

# Arguments given to the function are packed into a tuple

>>> my_function(1, 2, 3)
(1, 2, 3)

>>> my_function("Hello")
("Hello")

>>> my_function(1, 2, 3, "Hello", "Mars")
(1, 2, 3, "Hello", "Mars")
```

Cách dùng `**kwargs`:

```python
# This function is defined to take any number of keyword arguments

>>> def my_function(**kwargs):
...   print(kwargs)

# Arguments given to the function are packed into a dictionary

>>> my_function(a=1, b=2, c=3)
{"a": 1, "b": 2, "c": 3}
```

`*args` và `**kwargs` cũng có thể dùng kết hợp với nhau:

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

Bạn cũng có thể viết thêm các tham số (*parameter*) trước `*args` để nhận những đối số theo vị trí cụ thể.
Các đối số theo từ khóa riêng lẻ khi đó phải đứng trước `**kwargs`.

~~~~exercism/caution
[Các đối số phải được sắp xếp theo thứ tự](https://www.python-engineer.com/courses/advancedpython/18-function-arguments/) như sau:

`def my_function(<positional_args>, *args, <key-word_args>, **kwargs)`

Nếu không tuân theo thứ tự này, bạn sẽ gặp lỗi.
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

Viết sai thứ tự đối số sẽ dẫn đến lỗi:

```python
>>>def my_function(*args, a, b):
... print(args)

>>>my_function(1, 2, 3, 4, 5)
Traceback (most recent call last):
  File "c:\something.py", line 3, in <module>
    my_function(1, 2, 3, 4, 5)
TypeError: my_function() missing 2 required keyword-only arguments: 'a' and 'b'
```

### Unpacking khi gọi hàm

Bạn có thể dùng `*` để unpack một `list`/`tuple` chứa các đối số vào lời gọi hàm.
Điều này rất hữu ích với những hàm không nhận trực tiếp một `iterable`:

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

Dùng `*` để unpack với [hàm dựng sẵn `zip()`][zip] cũng là một trường hợp rất phổ biến.
Hàm `zip()` nhận nhiều đối tượng khả lặp và trả về một `list` các `tuples` gom nhóm các giá trị tương ứng từ mỗi đối tượng `iterable`:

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
[pep-3132]: https://peps.python.org/pep-3132/
[sorting algorithms]: https://realpython.com/sorting-algorithms-python/
[unpacking]: https://www.geeksforgeeks.org/unpacking-arguments-in-python/?ref=rp
[view-objects]: https://docs.python.org/3/library/stdtypes.html#dict-views
[zip]: https://docs.python.org/3/library/functions.html#zip
