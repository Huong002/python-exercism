<a id="about"></a>
# Tổng quan

Một [tuple][tuple] là một tập hợp _bất biến_ (*immutable*) gồm các phần tử xếp theo _thứ tự dãy_.

Giống như hầu hết các tập hợp (_xem các kiểu dựng sẵn [`list`][list], [`dict`][dict] và [`set`][set]_), `tuples` có thể chứa bất kỳ (hoặc nhiều) kiểu dữ liệu (*data type*) nào — bao gồm cả những `tuples` khác.
Bạn có thể duyệt qua các phần tử của một tuple bằng cấu trúc `for item in <tuple>`.
Nếu cần cả chỉ số lẫn giá trị của phần tử, bạn có thể dùng `for index, item in enumerate(<tuple>)`.

Giống như mọi [dãy][sequence], các phần tử trong `tuples` có thể được truy cập qua _cú pháp dấu ngoặc vuông_ dùng chỉ số `0-based index` tính từ bên trái hoặc `-1-based index` tính từ bên phải.
Bạn có thể sao chép toàn bộ hoặc một phần tuple bằng cú pháp *slice* hoặc `<tuple>.copy()`, đồng thời tuple hỗ trợ tất cả [các thao tác chung trên dãy][common sequence operations].
Vì mang tính *bất biến*, `tuples` **không** hỗ trợ [các thao tác trên dãy khả biến][mutable sequence operations] (*mutable*).

So với các kiểu tập hợp khác, tuple chiếm rất ít bộ nhớ và có thời gian truy cập hằng số (_O(1)_) khi dùng chỉ số.
Tuy nhiên, chúng không thể thay đổi kích thước, sắp xếp lại hay chỉnh sửa sau khi tạo, nên kém linh hoạt hơn khi dữ liệu cần thay đổi hoặc cập nhật thường xuyên.
Nếu bạn cần cập nhật hoặc mở rộng thường xuyên, `list`, `collections.deque`, hoặc `array.array` có thể là cấu trúc dữ liệu phù hợp hơn.

<br>

<a id="tuple-construction"></a>
## Khởi tạo tuple

Bạn có thể tạo tuple theo nhiều cách, bằng hàm tạo của lớp `tuple` hoặc khai báo `(<element_1>, <element_2>)` (_`tuple` literal_).

<a id="using-the-tuple-constructor-empty-or-with-an-iterable"></a>
### Dùng hàm tạo `tuple()` rỗng hoặc với một đối tượng *khả lặp* (*iterable*):

```python
>>> no_elements = tuple()
()

# The constructor *requires* an iterable, so single elements must be passed in a list or another tuple.
>>> one_element = tuple([16])
(16,)
```

Chuỗi vốn là kiểu khả lặp, nên việc truyền một `str` đơn lẻ làm đối số (*argument*) cho hàm tạo `tuple()` có thể cho ra kết quả bất ngờ:

```python
# String elements (characters) are iterated through and added to the tuple
>>> multiple_elements_string = tuple("Timbuktu")
('T', 'i', 'm', 'b', 'u', 'k', 't', 'u')
```

Các đối tượng khả lặp khác cũng được thêm từng phần tử một vào tuple:

```python
>>> multiple_elements_list = tuple(["Parrot", "Bird", 334782])
("Parrot", "Bird", 334782)

>>> multiple_elements_set = tuple({2, 3, 5, 7, 11})
(2,3,5,7,11)
```

Mặc định, việc duyệt qua một `dict` sẽ duyệt qua các **khoá**.
Để đưa cả khoá lẫn giá trị vào tuple được tạo từ dictionary, hãy dùng `<dict>.items()`, method này sẽ trả về một iterator gồm các `tuples` (`key`, `value`).

```python
>>> source_data = {"fish": "gold", "monkey": "brown"}

>>> multiple_elements_dict_1 = tuple(source_data)
('fish', 'monkey')

>>> multiple_elements_dict_2 = tuple(source_data.items())
(('fish', 'gold'), ('monkey', 'brown'))
```

<a id="declaring-a-tuple-as-a-literal"></a>
#### Khai báo một tuple dưới dạng *literal*:

Vì hàm tạo `tuple()` chỉ nhận các đối tượng _khả lặp_ (hoặc không nhận gì) làm đối số, việc tạo một tuple chỉ có một phần tử sẽ dễ dàng hơn nhiều nếu dùng cách khai báo literal.

```python
>>> no_elements = ()
()

>>> one_element = ("Guava",)
("Guava",)
```

Lưu ý rằng nhìn chung bạn **không** bắt buộc phải có dấu ngoặc đơn để tạo một `tuple` literal — chỉ cần dấu phẩy là đủ.
Tuy nhiên, dùng `(<element_1>, <element_2>)` được xem là dễ đọc hơn trong hầu hết các trường hợp.
Dấu ngoặc đơn cũng bắt buộc trong những trường hợp dễ gây nhập nhằng, chẳng hạn như tuple rỗng, tuple một phần tử, hoặc khi truyền một tuple làm đối số cho hàm.

```python
>>> elements_separated_with_commas = "Parrot", "Bird", 334782
("Parrot", "Bird", 334782)

>>> elements_with_commas_and_parentheses = ("Triangle", 60, 60, 60)
("Triangle", 60, 60, 60)
```

Các cấu trúc dữ liệu khác cũng có thể làm phần tử của `tuple`, bao gồm cả những `tuples` khác.

```python
>>> nested_data_structures = ({"fish": "gold", "monkey": "brown", "parrot" : "grey"}, ("fish", "mammal", "bird"))
({"fish": "gold", "monkey": "brown", "parrot" : "grey"}, ("fish", "mammal", "bird"))

>>> nested_data_structures_1 = (["fish", "gold", "monkey", "brown", "parrot", "grey"], ("fish", "mammal", "bird"))
(["fish", "gold", "monkey", "brown", "parrot", "grey"], ("fish", "mammal", "bird"))
```

Bạn có thể nối các tuple bằng toán tử cộng `+`; thao tác này sẽ unpacking từng `tuple` và tạo ra một `tuple` mới kết hợp cả hai.

```python
>>> new_via_concatenate = ("George", 5) + ("cat", "Tabby")
("George", 5, "cat", "Tabby")

#likewise, using the multiplication operator * is the equivalent of using + n times
>>> first_group = ("cat", "dog", "elephant")

>>> multiplied_group = first_group * 3
('cat', 'dog', 'elephant', 'cat', 'dog', 'elephant', 'cat', 'dog', 'elephant')
```

<a id="accessing-data"></a>
## Truy cập dữ liệu

Các phần tử bên trong tuple (_giống như các kiểu dãy khác là `str` và `list`_) có thể được truy cập thông qua _cú pháp dấu ngoặc vuông_.
Chỉ số có thể tính từ **`left`** --> **`right`** (_bắt đầu từ không_) hoặc **`right`** --> **`left`** (_bắt đầu từ -1_).
Tuple cũng có thể được sao chép toàn bộ hoặc một phần bằng cú pháp *slice* hoặc dùng `<tuple>.copy()`.

```python
>>> student_info = ("Alyssa", "grade 3", "female", 8)

#name is at index 0 or index -4
>>> student_name = student_info[0]
Alyssa

>>> student_name = student_info[-4]
Alyssa

#age is at index 3 or index -1
>>> student_age_1 = student_info[3]
8

>>> student_age_2 = student_info[-1]
8
```

<a id="iteration-over-elements"></a>
## Duyệt qua các phần tử

Các phần tử bên trong tuple có thể được _duyệt qua_ trong vòng lặp bằng cú pháp `for item in <tuple>`.
Nếu cần cả chỉ số lẫn giá trị, bạn có thể dùng `for index, item in enumerate(<tuple>)`.

```python
>>> student_info = ("Alyssa", "grade 3", "female", 8)
>>> for item in student_info:
...   print(item)
...
Alyssa
grade 3
female
8

>>> for index, item in enumerate(student_info):
...  print("Index is: " + str(index) + ", value is: " + str(item) + ".")
...
Index is: 0, value is: Alyssa.
Index is: 1, value is: grade 3.
Index is: 2, value is: female.
Index is: 3, value is: 8.
```

<a id="tuples-as-homogeneous-information"></a>
## Tuple như một khối thông tin đồng nhất

Tuple thường được dùng làm các _bản ghi_ chứa dữ liệu đồng nhất về mặt _tổ chức_ hoặc _ý niệm_, và được xử lý như một đơn vị thông tin duy nhất — ngay cả khi từng phần tử riêng lẻ thuộc các kiểu dữ liệu _không đồng nhất_.

```python
>>> student_info = ("Alyssa", "grade 3", "female", 8)
```

Tuple cũng được dùng khi cần các dãy dữ liệu đồng nhất, bất biến để đáp ứng tính [`hashability`][hashability], lưu trữ trong một `set`, hoặc tạo khoá cho dictionary.

Lưu ý rằng dù `tuples` trong hầu hết trường hợp là _bất biến_, vì chúng có thể chứa _bất kỳ_ cấu trúc dữ liệu hay đối tượng nào nên chúng vẫn có thể _trở nên khả biến_ nếu bất kỳ phần tử nào bên trong là một _kiểu khả biến_.
Việc đặt một kiểu dữ liệu khả biến vào trong một `tuple` sẽ khiến `tuple` bao ngoài đó trở nên **không thể hash được** (**un-hashable**).

```python
>>> cmyk_color_map = {
        (.69, .3, .48, .1) : ("Teal 700", (59, 178, 146), 0x3BB292),
        (0, .5, 1, 0) : ("Pantone 151", (247, 127, 1), 0xF77F01),
        (.37, .89, 0, .44) : ("Pantone 267", (89, 16, 142), 0x59108E),
        (0, 1, .46, .45) : ("Pantone 228", (140, 0, 76), 0x8C004C)
    }

>>> unique_rgb_colors = {
        (59, 178, 146),
        (247, 127, 1),
        (89, 16, 142),
        (140, 0, 76),
        (76, 0, 140)
     }

>>> teal_700 = hash((59, 178, 146))

>>> teal_700 = hash(("Pantone 228", [(140, 0, 76), 0x8C004C]))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: unhashable type: 'list'
```

<a id="extended-tuples-and-related-data-types"></a>
## Tuple mở rộng và các kiểu dữ liệu liên quan

Tuple thường được dùng làm các _bản ghi_, nhưng dữ liệu bên trong chỉ có thể truy cập theo _vị trí_/_chỉ số_.
Lớp [`namedtuple()`][namedtuple] trong module [`collections`][collections] mở rộng chức năng cơ bản của tuple để cho phép truy cập các phần tử theo _tên_.
Ngoài ra, bạn có thể áp dụng [`dataclass`][dataclass] để có tính năng attribute có tên tương tự, với một số [ưu và nhược điểm][dataclass pros and cons].

[collections]: https://docs.python.org/3/library/collections.html#module-collections
[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[dataclass pros and cons]: https://stackoverflow.com/questions/51671699/data-classes-vs-typing-namedtuple-primary-use-cases
[dataclass]: https://docs.python.org/3/library/dataclasses.html
[dict]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[hashability]: https://docs.python.org/3/glossary.html#hashable
[list]: https://docs.python.org/3/library/stdtypes.html#list
[mutable sequence operations]: https://docs.python.org/3/library/stdtypes.html#mutable-sequence-types
[namedtuple]: https://docs.python.org/3/library/collections.html#collections.namedtuple
[sequence]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[set]: https://docs.python.org/3/library/stdtypes.html#set
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
