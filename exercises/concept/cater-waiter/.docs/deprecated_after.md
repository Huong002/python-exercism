# Sau khi hoàn thành

Trong Python, một [tuple](https://github.com/exercism/v3/blob/master/languages/python/reference/concepts/builtin_types/tuple.md) là một tập hợp bất biến (*immutable*) gồm các phần tử xếp theo _thứ tự_.
Giống như hầu hết các kiểu tập hợp khác (_xem các kiểu tích hợp sẵn [`list`](https://github.com/exercism/v3/blob/master/languages/python/reference/concepts/builtin_types/list.md), [`dict`](https://github.com/exercism/v3/blob/master/languages/python/reference/concepts/builtin_types/dict.md) và [`set`](https://github.com/exercism/v3/blob/master/languages/python/reference/concepts/builtin_types/set.md)_), tuple có thể chứa bất kỳ kiểu dữ liệu (*data type*) nào (hoặc nhiều kiểu khác nhau) -- bao gồm cả các tuple khác.
Giống như mọi [kiểu tuần tự](https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range), các phần tử được tham chiếu bằng chỉ số bắt đầu từ 0 và có thể sao chép toàn bộ hoặc một phần thông qua _cú pháp slice_.
Tuple hỗ trợ mọi [thao tác tuần tự thông dụng](https://docs.python.org/3/library/stdtypes.html#common-sequence-operations).

Tuple chiếm rất ít bộ nhớ so với các kiểu tập hợp khác và có thời gian truy cập không đổi (_O(1)_).
Tuy nhiên, chúng không thể thay đổi kích thước, sắp xếp hay chỉnh sửa sau khi tạo, nên kém linh hoạt hơn khi dữ liệu cần cập nhật hoặc thay đổi thường xuyên.

## Khởi tạo Tuple

Tuple có thể được tạo theo nhiều cách, dùng hàm khởi tạo lớp `tuple` hoặc khai báo literal `tuple`.

### Dùng hàm khởi tạo `tuple()` rỗng hoặc với một _khả lặp (*iterable*)_:

```python
>>> no_elements = tuple()
()

#the string elements (characters) are iterated through and added to the tuple
>>> multiple_elements_string = tuple("Timbuktu")
('T', 'i', 'm', 'b', 'u', 'k', 't', 'u')

>>> multiple_elements_list = tuple(["Parrot", "Bird", 334782])
("Parrot", "Bird", 334782)

>>> multiple_elements_set = tuple({2, 3, 5, 7, 11})
(2,3,5,7,11)


"""
Mặc định, vòng lặp trên dictionary sẽ duyệt qua các key.
Để đưa cả key lẫn value vào một tuple tạo từ dictionary, hãy dùng dict.items(),
phương thức trả về danh sách các tuple (key, value).
"""
source_data = {"fish": "gold", "monkey": "brown"}
>>> multiple_elements_dict_1 = tuple(source_data)
('fish', 'monkey')

>>> multiple_elements_dict_2 = tuple(source_data.items())
(('fish', 'gold'), ('monkey', 'brown'))


"""
Vì constructor của tuple chỉ nhận _iterable_ (hoặc không nhận đối số nào), nên cách dễ hơn nhiều
là tạo tuple một phần tử bằng cú pháp literal.
"""
>>> one_element = tuple([16])
(16,)

```

#### Khai báo tuple dưới dạng _literal_:

```python
>>> no_elements = ()
()

>>> one_element = ("Guava",)
("Guava",)

>>> elements_separated_with_commas = "Parrot", "Bird", 334782
("Parrot", "Bird", 334782)

>>> elements_with_commas_and_parentheses = ("Triangle", 60, 60, 60)
("Triangle", 60, 60, 60)

>>> nested_data_structures = ({"fish": "gold", "monkey": "brown", "parrot" : "grey"}, ("fish", "mammal", "bird"))
({"fish": "gold", "monkey": "brown", "parrot" : "grey"}, ("fish", "mammal", "bird"))

#using the plus + operator unpacks each tuple and creates a new tuple.
>>> new_via_concatenate = ("George", 5) + ("cat", "Tabby")
("George", 5, "cat", "Tabby")

#likewise, using the multiplication operator * is the equvilent of using + n times
>>> first_group = ("cat", "dog", "elephant")

>>> multiplied_group = first_group * 3
('cat', 'dog', 'elephant', 'cat', 'dog', 'elephant', 'cat', 'dog', 'elephant')

```

Lưu ý rằng thông thường không _bắt buộc_ phải có dấu ngoặc đơn để tạo literal `tuple` - chỉ cần dấu phẩy là đủ.
Dấu ngoặc đơn chỉ bắt buộc trong các trường hợp có thể gây nhập nhằng, chẳng hạn tuple rỗng, tuple một phần tử hoặc khi truyền tuple làm đối số (*argument*) cho một hàm.

## Tuple dùng để nhóm thông tin liên quan

Tuple thường được dùng làm _bản ghi_ chứa dữ liệu không đồng nhất nhưng có liên quan về mặt _tổ chức_ hoặc _khái niệm_, được xử lý như một đơn vị thông tin duy nhất.

```python

>>> student_info = ("Alyssa", "grade 3", "female", 8 )

```

Tuple cũng được dùng khi cần các chuỗi dữ liệu bất biến đồng nhất để đảm bảo tính [`hashability`](https://docs.python.org/3/glossary.html#hashable), lưu trữ trong một `set`, hoặc tạo khoá trong `dict`.

Lưu ý rằng dù tuple trong hầu hết trường hợp là _bất biến_, vì chúng có thể chứa _bất kỳ_ cấu trúc dữ liệu hoặc đối tượng nào, chúng vẫn có thể bị thay đổi nếu một trong các phần tử bên trong là _kiểu khả biến (*mutable*)_.
Việc đặt một kiểu dữ liệu khả biến vào bên trong tuple sẽ khiến tuple chứa nó không còn hashable nữa.

```python

>>> cmyk_color_map = {
                      (.69, .3, .48, .1) : ("Teal 700", (59, 178, 146), 0x3BB292),
                      (0, .5, 1, 0) : ("Pantone 151", (247, 127, 1), 0xF77F01),
                      (.37, .89, 0, .44) : ("Pantone 267", (89, 16, 142), 0x59108E),
                      (0, 1, .46, .45) : ("Pantone 228", (140, 0, 76), 0x8C004C)
                     }

>>>> unique_rgb_colors = {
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

## Truy cập dữ liệu bên trong tuple

Các phần tử bên trong tuple (_tương tự các kiểu tuần tự `string` và `list`_) có thể được truy cập bằng chỉ số bắt đầu từ 0 và _cú pháp ngoặc vuông_.
Chỉ số có thể tính từ **`left`** --> **`right`** (_bắt đầu từ 0_) hoặc từ **`right`** --> **`left`** (_bắt đầu từ -1_).

Các phần tử bên trong tuple cũng có thể được _lặp qua_ trong vòng lặp bằng cú pháp `for item in`.

```python

>>> student_info = ("Alyssa", "grade 3", "female", 8 )

#name is at index 0 or index -4
>>> student_name = student_info[0]
Alyssa

>>> student_name = student_info[-4]
Alyssa

#grade is at index 1 or index -3
>>> student_grade = student_info[1]
'grade 3'

>>> student_grade = student_info[-3]
'grade 3'

#age is at index 3 or index -1
>>> student_age_1 = student_info[3]
8

>>> student_age_2 = student_info[-1]
8


>>> for item in student_info:
>>>     print(item)

....
Alyssa
grade 3
female
8

```

## Tuple mở rộng và các kiểu dữ liệu liên quan

Tuple thường được dùng làm _bản ghi_, nhưng dữ liệu bên trong chỉ truy cập được qua _vị trí_/_chỉ số_.
Lớp [`namedtuple()`](https://docs.python.org/3/library/collections.html#collections.namedtuple) trong module [`collections`](https://docs.python.org/3/library/collections.html#module-collections) mở rộng tính năng tuple cơ bản để cho phép truy cập phần tử theo _tên_.
Ngoài ra, bạn có thể dùng một [`dataclass`](https://docs.python.org/3/library/dataclasses.html) để có tính năng thuộc tính đặt tên tương tự, với một số [ưu và nhược điểm](https://stackoverflow.com/questions/51671699/data-classes-vs-typing-namedtuple-primary-use-cases).
