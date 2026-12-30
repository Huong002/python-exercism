# Giới thiệu

Một dictionary (`dict`) trong Python là cấu trúc dữ liệu liên kết các _key_ (khoá) [hashable][term-hashable] với các _value_ (giá trị), và được biết đến trong các ngôn ngữ lập trình khác với tên [bảng băm][hashtable-wikipedia] có thể thay đổi kích thước, hashmap, hoặc [mảng liên kết][associative-array].
Dictionary là [kiểu ánh xạ][mapping-types-dict] tích hợp sẵn duy nhất của Python.


`Keys` phải hashable và là duy nhất trong toàn bộ dictionary.
Kiểu của key có thể là `numbers`, `str`, hoặc `tuples` (chứa các giá trị _bất biến (*immutable*)_).
Chúng không được chứa các cấu trúc dữ liệu _khả biến (*mutable*)_ như `lists`, `dict`, hoặc `set`.
Từ Python 3.7 trở đi, thứ tự các key trong `dict` được đảm bảo theo đúng thứ tự chèn vào.

`values` có thể thuộc bất kỳ kiểu dữ liệu (*data type*) hoặc cấu trúc nào.
Các value cũng có thể lồng nhau _tuỳ ý_, nên chúng có thể bao gồm list lồng trong list, dictionary con, và các cấu trúc dữ liệu tuỳ biến hoặc phức hợp khác.

Khi đã biết một `key`, dictionary có thể truy xuất `value` trong thời gian hằng số (tính trung bình), _không phụ thuộc vào số lượng phần tử_.
So với việc tìm kiếm một giá trị trong `list` hoặc `array` (_khi không biết vị trí `index`_ ), `dict` tốn nhiều bộ nhớ hơn đáng kể nhưng có tốc độ truy xuất rất nhanh.
Dictionary đặc biệt hữu ích khi tập hợp phần tử lớn và cần được truy cập, cập nhật thường xuyên.


## Khởi tạo dictionary

Bạn có thể tạo dictionary theo nhiều cách.
Hai cách đơn giản nhất là dùng hàm tạo `dict()` hoặc khai báo một `dict` _literal_.

### Hàm tạo lớp `dict()`

`dict()` (_hàm tạo của lớp dictionary_) có thể nhận bất kỳ đối tượng khả lặp (*iterable*) nào chứa các cặp `key`, `value`, hoặc một loạt đối số (*argument*) dạng `<name>=<value>`:

```python
#Passing a list of key,value tuples.
>>> wombat = dict([('name', 'Wombat'),('speed', 23),('land_animal', True)])
{'name': 'Wombat', 'speed': 23, 'land_animal': True}


#Using key=value arguments.
>>> bear = dict(name="Black Bear", speed=40, land_animal=True)
{'name': 'Black Bear', 'speed': 40, 'land_animal': True}
```

### Dictionary literal

Bạn cũng có thể khai báo trực tiếp một `dict` dưới dạng _dictionary literal_, dùng cặp dấu ngoặc nhọn (`{}`) bao quanh các cặp `key : value`:

```python
>>> whale = {"name": "Blue Whale", "speed": 35, "land_animal": False}
{'name': 'Blue Whale', 'speed': 35, 'land_animal': False}
```

## Truy cập giá trị trong dictionary

Bạn có thể truy cập một phần tử trong dictionary bằng cách đặt _key_ trong cặp dấu ngoặc vuông (`[]`).
Nếu `key` không tồn tại trong `dict`, ngoại lệ (*exception*) `KeyError` sẽ được ném ra:

```python
>>> bear["speed"]
40

>>> bear["color"]
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'color'
```

Truy cập phần tử qua method `.get(<key>, <default value>)` giúp tránh gặp lỗi `KeyError`:

```python
>>> bear.get("color", 'not found')
'not found'
```

## Thay đổi hoặc thêm giá trị vào dictionary

Bạn có thể thay đổi `value` của một phần tử bằng cách gán giá trị mới cho _key_ tương ứng:

```python
#Assigning the value "Grizzly Bear" to the name key.
>>> bear["name"] = "Grizzly Bear"
{'name': 'Grizzly Bear', 'speed': 40, 'land_animal': True}

>>> whale["speed"] = 25
{'name': 'Blue Whale', 'speed': 25, 'land_animal': False}
```

Bạn cũng có thể _thêm_ các cặp `key`:`value` mới theo cách tương tự:

```python
# Adding a new "color" key with a new "tawney" value.
>>> bear["color"] = 'tawney'
{'name': 'Grizzly Bear', 'speed': 40, 'land_animal': True, 'color': 'tawney'}

>>> whale["blowholes"] = 1
{'name': 'Blue Whale', 'speed': 25, 'land_animal': False, 'blowholes': 1}
```

## Xoá phần tử khỏi dictionary bằng `.pop()`

Bạn có thể dùng method `.pop(<key>)` để xoá một phần tử khỏi dictionary.
`.pop()` xoá cặp (`key`, `value`) và trả về `value` để bạn sử dụng.
Tương tự `.get()`, `.pop(<key>)` chấp nhận đối số thứ hai (_`dict.pop(<key>, <default value>)`_) để trả về khi không tìm thấy `key`.
Cách này giúp ngăn ngoại lệ `KeyError` được ném ra:

```python
#Using .pop() removes both the key and value, returning the value.
>>> bear.pop("name")
'Grizzly Bear'


#The "name" key is now removed from the dictionary.
#Attempting .pop() a second time will throw a KeyError.
>>> bear.pop("name")
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
KeyError: 'name'


#Using a default argument with .pop() will prevent a KeyError from a missing key.
>>> bear.pop("name", "Unknown")
'Unknown'
```

## Duyệt qua dictionary

Khi duyệt qua dictionary bằng `for item in dict` hoặc `while item`, mặc định vòng lặp chỉ lặp qua các _key_.
Bạn có thể truy cập _value_ ngay trong cùng vòng lặp bằng _dấu ngoặc vuông_:

```python
>>> for key in bear:
>>>     print((key, bear[key])) #this forms a tuple of (key, value) and prints it.
('name', 'Black Bear')
('speed', 40)
('land_animal', True)
```

Bạn cũng có thể dùng method `.items()`, tự động trả về các `tuple` (`key`, `value`):

```python
#dict.items() forms (key, value tuples) that can be unpacked and iterated over.
>>> for key, value in whale.items():
>>>     print(key, ":", value)
name : Blue Whale
speed : 25
land_animal : False
blowholes : 1
```

Tương tự, method `.keys()` sẽ trả về các `keys` và method `.values()` sẽ trả về các `values`.

[associative-array]: https://en.wikipedia.org/wiki/Associative_array#:~:text=In%20computer%20science%2C%20an%20associative,a%20function%20with%20finite%20domain.
[hashtable-wikipedia]: https://en.wikipedia.org/wiki/Hash_table
[mapping-types-dict]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[term-hashable]: https://docs.python.org/3/glossary.html#term-hashable
