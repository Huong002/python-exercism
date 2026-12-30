# Giới thiệu

Một từ điển (`dict`) trong Python là cấu trúc dữ liệu liên kết các _khoá_ [hashable][term-hashable] với các _giá trị_, và trong các ngôn ngữ lập trình khác nó được biết đến như một [bảng băm (*hash table*)][hashtable-wikipedia] có thể thay đổi kích thước, hashmap, hoặc [mảng liên kết (*associative array*)][associative-array].
Từ điển là [kiểu ánh xạ (*mapping type*)][mapping-types-dict] tích hợp sẵn duy nhất của Python.

`keys` phải là hashable và duy nhất trong toàn bộ từ điển.
Kiểu dữ liệu (*data type*) của khoá có thể bao gồm `number`, `str`, hoặc `tuple` (gồm các giá trị _bất biến (*immutable*)_).
Chúng không thể chứa các cấu trúc dữ liệu _khả biến (*mutable*)_ như `list`, `dict`, hoặc `set`.
Kể từ Python 3.7, thứ tự khoá trong `dict` được đảm bảo đúng theo thứ tự mà các phần tử được chèn vào.

`values` có thể thuộc bất kỳ kiểu hoặc cấu trúc dữ liệu nào.
Các giá trị cũng có thể lồng nhau _tuỳ ý_, vì vậy chúng có thể bao gồm danh sách lồng danh sách, từ điển con, và các cấu trúc dữ liệu tuỳ chỉnh hoặc phức hợp khác.

Khi có một `key`, từ điển có thể truy xuất `value` trong thời gian (trung bình) là hằng số (_không phụ thuộc vào số lượng phần tử_).
So với việc tìm kiếm một giá trị bên trong `list` hoặc `array` (_mà không biết vị trí `index`_), một `dict` sử dụng nhiều bộ nhớ hơn đáng kể, nhưng có tốc độ truy xuất rất nhanh.

Từ điển đặc biệt hữu ích trong các tình huống có tập hợp phần tử lớn và cần được truy cập cũng như cập nhật thường xuyên.


## Khởi tạo từ điển

Từ điển có thể được tạo bằng nhiều cách khác nhau, bao gồm:
- Sử dụng class method [`fromkeys()`][fromkeys].
- Sử dụng [dict comprehension][dict-comprehensions].
- Gộp hai từ điển thông qua unpacking (`**`).
- Gộp các từ điển thông qua toán tử `|` (_cập nhật_).
- Sử dụng vòng lặp để lần lượt thêm các phần tử vào một `dict` rỗng đã được tạo trước đó.

Hai cách đơn giản nhất là sử dụng _hàm tạo_ (*constructor*) của từ điển và _ký hiệu từ điển trực tiếp_ (*dictionary literal*).

### Hàm tạo từ điển

`dict()` (_hàm tạo của lớp `dict`_) có thể được dùng với bất kỳ đối tượng khả lặp (*iterable*) nào chứa các cặp `key`, `value`.
Nó cũng có thể được gọi với một loạt các _đối số (*argument*)_ dạng `<name>=<value>`:

```python
# Passing a list of key,value tuples.
>>> wombat = dict([('name', 'Wombat'),
...              ('speed', 23),
...              ('land_animal', True)])
{'name': 'Wombat', 'speed': 23, 'land_animal': True}


# Using key=value arguments.
>>> bear = dict(name="Black Bear",
...             speed=40,
...             land_animal=True)
{'name': 'Black Bear', 'speed': 40, 'land_animal': True}
```

[Tài liệu về `dict`][dicts-docs] trình bày thêm các biến thể và tuỳ chọn khác khi sử dụng hàm tạo.


### Ký hiệu từ điển trực tiếp

Một từ điển cũng có thể được nhập trực tiếp dưới dạng _dictionary literal_, sử dụng dấu ngoặc nhọn (`{}`) bao quanh các cặp `key : value`.
Các phần tử nằm trong `{}` cũng có thể đặt trên các dòng riêng biệt:

```python
>>> whale = {"name": "Blue Whale", 
             "speed": 35, 
             "land_animal": False}
{'name': 'Blue Whale', 'speed': 35, 'land_animal': False}

>>> wombat = {'name': 'Wombat',
              'speed': 23,
              'land_animal': True,
              'color': 'Brindle'}

>>> wombat
{'name': 'Wombat', 'speed': 23, 'land_animal': True, 'color': 'Brindle'}
```

### Từ điển lồng nhau

Các từ điển có thể được lồng nhau tuỳ ý:

```python
animals = {
    "Real" : {
        "Winged" : {
            "Sparrow" : {'name': 'sparrow','speed': 12, 'land_animal': True},
            "Kestrel" : {'name': 'kestrel', 'speed': 15, 'land_animal': True}
           },
        "Legged" : {
            "Wombat" : {'name': 'Wombat', 'speed': 23, 'land_animal': True},
            "Black Bear": {'name': 'Black Bear', 'speed': 40, 'land_animal': True},
            "Polecat" : {'name': 'Polecat', 'speed': 15, 'land_animal': True}
           },
        "Other" :  {
            "Whale" : {'name': 'Blue Whale', 'speed': 35, 'land_animal': False},
            "Orca" : {'name': 'Orca', 'speed': 45, 'land_animal': False},
            "Snake" : {'name': 'Python', 'speed': 25, 'land_animal': True}
            }
        },
        
    "Imaginary": {
        "Winged" : {
            "Dragon" : {'name': 'Fire Dragon','speed': 100, 'land_animal': True},
            "Phoenix" : {'name': 'Phoenix', 'speed': 1500, 'land_animal': True}
            },
        "Legged" : {
            "Sphinx" : {'name': 'Sphinx','speed': 10, 'land_animal': True},
            "Minotaur" : {'name': 'Minotaur', 'speed': 5, 'land_animal': True}
            },
        "Other" :  {}
        }
   }
```

## Truy cập giá trị trong `dict`

Bạn có thể truy cập một `value` trong từ điển bằng cách đặt _khoá_ trong dấu ngoặc vuông.
Nếu khoá không tồn tại trong từ điển, một `KeyError` sẽ được ném ra:

```python
>>> bear["speed"]
40

>>> bear["color"]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'color'
```

Truy cập phần tử qua method `get(<key>, <default value>)` có thể tránh được lỗi `KeyError`:

```python
>>> bear.get("color", 'not found')
'not found'
```

### Truy cập phần tử trong từ điển lồng nhau

Để truy cập các phần tử trong từ điển lồng nhau, hãy dùng các cặp ngoặc vuông liên tiếp.
Nếu một khoá nào đó bị thiếu, lỗi KeyError thông thường sẽ được ném ra:

```python
# Using the animals nested dictionary.
>>> animals["Real"]["winged"]["Kestrel"]["speed"]
15

>>> animals["Imaginary"]["winged"]["Kestrel"]["speed"]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'Kestrel'
```

Để tránh `KeyError`, bạn có thể dùng `.get()`, nhưng các lời gọi `.get()` phải được _nối chuỗi_ (*chained*):

```python
# Using the animals nested dictionary.
# Note the use of parenthesis to enable placing the 
# .get() calls on separate lines.
>>> (animals.get("Imaginary", {})
            .get("Legged", {})
            .get("Sphinx", {})
            .get("Color", "I have no idea!"))
'I have no idea!'
```

## Thay đổi hoặc thêm giá trị vào từ điển

Bạn có thể thay đổi `value` của một phần tử bằng cách gán giá trị mới cho _khoá_ của nó:

```python
# Assigning the value "Grizzly Bear" to the name key.
>>> bear["name"] = "Grizzly Bear"
{'name': 'Grizzly Bear', 'speed': 40, 'land_animal': True}

>>> whale["speed"] = 25
{'name': 'Blue Whale', 'speed': 25, 'land_animal': False}
```

Các cặp `key`:`value` mới cũng có thể được _thêm vào_ theo cách tương tự:

```python
# Adding a new "color" key with a new "tawney" value.
>>> bear["color"] = 'tawney'
{'name': 'Grizzly Bear', 'speed': 40, 'land_animal': True, 'color': 'tawney'}

>>> whale["blowholes"] = 1
{'name': 'Blue Whale', 'speed': 25, 'land_animal': False, 'blowholes': 1}
```


## Xoá phần tử khỏi từ điển (dùng pop và del)

Bạn có thể dùng method `<dict>.pop(<key>)` để xoá một phần tử khỏi từ điển.
`<dict>.pop()` xoá cặp (`key`, `value`) và trả về `value` để bạn sử dụng.
Tương tự `<dict>.get()`, `<dict>.pop(<key>)` nhận đối số thứ hai (_`<dict>.pop(<key>, <default value>)`_) sẽ được trả về nếu không tìm thấy `key`.
Điều này giúp ngăn `KeyError` xảy ra:

```python
# Using .pop() removes both the key and value, returning the value.
>>> bear.pop("name")
'Grizzly Bear'


# The "name" key is now removed from the dictionary.
# Attempting .pop() a second time will throw a KeyError.
>>> bear.pop("name")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'name'


# Using a default argument with .pop() will 
# prevent a KeyError from a missing key.
>>> bear.pop("name", "Unknown")
'Unknown'
```

Bạn cũng có thể dùng câu lệnh (*statement*) `del` để xoá một hoặc nhiều phần tử.
Một lỗi `KeyError` sẽ được ném ra nếu không tìm thấy phần tử cần xoá trong từ điển:

```python
>>> wombat = {'name': 'Wombat',
              'speed': 23,
              'land_animal': True,
              'color': 'Brindle',
              'talent': 'Singing',
              'size': 'small'}

# Remove a single entry from the dictionary.
>>> del wombat["color"]
>>> wombat
{'name': 'Wombat', 'speed': 23, 'land_animal': True, 'talent': 'Singing', 'size': 'small'}


# Remove multiple entries from the dictionary.
>>> del wombat["talent"], wombat["size"]
>>> wombat
{'name': 'Wombat', 'speed': 23, 'land_animal': True}


# Attempting a deletion of a non-existent key raises a KeyError
>>> del wombat["number_of_legs"]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'number_of_legs'
```

## Duyệt qua từ điển

Duyệt qua từ điển bằng `for item in dict` hoặc `while item` mặc định sẽ lặp qua các _khoá_.
Bạn có thể truy cập các _giá trị_ ngay trong cùng vòng lặp đó bằng _dấu ngoặc vuông_:

```python
>>> for key in bear:
...     print((key, bear[key])) # <--This prints a tuple of (key, value).
('name', 'Black Bear')
('speed', 40)
('land_animal', True)
```

Bạn cũng có thể sử dụng method `.items()`, method này trả về các bộ (`key`, `value`):

```python
# dict.items() forms (key, value tuples) that can be 
# unpacked and iterated over.
>>> for key, value in whale.items():
...     print(key, ":", value)
name : Blue Whale
speed : 25
land_animal : False
blowholes : 1
```

Tương tự, `.keys()` sẽ trả về các `keys` và `.values()` sẽ trả về các `values`.

Để hiểu chi tiết về từ điển trong Python, [tài liệu chính thức][dicts-docs] là một điểm khởi đầu tuyệt vời, hoặc bạn cũng có thể xem qua bài hướng dẫn trên [W3-Schools][how-to-dicts].


## Mở rộng chức năng từ điển: Module Collections

Module [`collections`][collections-docs] bổ sung các chức năng chuyên biệt cho những kiểu dữ liệu dạng tập hợp tiêu chuẩn của Python (`dict`, `set`, `list`, `tuple`).
Ba lớp dựa trên từ điển hữu ích nhất gồm:

- [`Counter`][counter-dicts] tự động đếm các phần tử và trả về một `dict` với các phần tử làm khoá và số lần xuất hiện làm giá trị.
- [`OrderedDict`][ordered-dicts-docs] cung cấp các method chuyên biệt để sắp xếp thứ tự các phần tử trong từ điển.
- [`defaultdict`][default-dicts] sử dụng một hàm khởi tạo (*factory method*) để đặt giá trị mặc định nếu không tìm thấy `key` khi cố truy xuất hoặc gán giá trị cho một phần tử trong từ điển.

[associative-array]: https://en.wikipedia.org/wiki/Associative_array#:~:text=In%20computer%20science%2C%20an%20associative,a%20function%20with%20finite%20domain.
[collections-docs]: https://docs.python.org/3/library/collections.html
[counter-dicts]: https://docs.python.org/3/library/collections.html#collections.Counter
[default-dicts]: https://docs.python.org/2/library/collections.html#collections.defaultdict
[dict-comprehensions]: https://www.learnbyexample.org/python-dictionary-comprehension/
[dicts-docs]: https://docs.python.org/3/tutorial/datastructures.html#dictionaries
[fromkeys]: https://www.w3schools.com/python/ref_dictionary_fromkeys.asp
[hashtable-wikipedia]: https://en.wikipedia.org/wiki/Hash_table
[how-to-dicts]: https://www.w3schools.com/python/python_dictionaries.asp
[mapping-types-dict]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[ordered-dicts-docs]: https://docs.python.org/3/library/collections.html#collections.OrderedDict
[term-hashable]: https://docs.python.org/3/glossary.html#term-hashable
