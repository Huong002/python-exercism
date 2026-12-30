<a id="introduction"></a>
# Giới thiệu

Trong Python, một [tuple][tuple] là một tập hợp các phần tử _bất biến (*immutable*)_ nằm theo _thứ tự_.
Giống như hầu hết các kiểu tập hợp khác, `tuples` có thể chứa bất kỳ (hoặc nhiều) kiểu dữ liệu (*data type*) nào — bao gồm cả những `tuples` khác.
Tuple hỗ trợ tất cả các [thao tác chuỗi thứ tự phổ biến][common sequence operations], nhưng **không** hỗ trợ các [thao tác chuỗi thứ tự khả biến][mutable sequence operations].

Các phần tử của tuple có thể được lặp qua bằng cấu trúc `for item in <tuple>`.
Nếu cần cả chỉ số lẫn giá trị phần tử, bạn có thể dùng `for index, item in enumerate(<tuple>)`.
Giống như mọi chuỗi thứ tự khác, các phần tử bên trong `tuples` có thể được truy cập qua _ký pháp ngoặc vuông_ bằng chỉ số `0-based index` tính từ trái sang hoặc `-1-based index` tính từ phải sang.
Tuple cũng có thể được sao chép toàn bộ hoặc một phần bằng ký pháp slice (_`<tuple>[<start>:<stop>:<step>]`_).


<a id="tuple-construction"></a>
## Khởi tạo tuple

Bạn có thể tạo tuple theo nhiều cách, bằng hàm khởi tạo lớp `tuple(<iterable>)` hoặc bằng khai báo trực tiếp (`tuple` literal).

<a id="using-the-tuple-constructor-empty-or-with-an-iterable"></a>
### Dùng hàm khởi tạo `tuple()` rỗng hoặc với một đối tượng khả lặp (*iterable*):

```python
>>> no_elements = tuple()
()

# The constructor *requires* an iterable, so single elements must be passed in a list or another tuple.
>>> one_element = tuple([16])
(16,)
```

Chuỗi ký tự có tính khả lặp, nên việc truyền một `str` đơn lẻ làm đối số (*argument*) cho hàm khởi tạo `tuple()` có thể mang lại kết quả bất ngờ:

```python
# String elements (characters) are iterated through and added to the tuple
>>> multiple_elements_string = tuple("Timbuktu")
('T', 'i', 'm', 'b', 'u', 'k', 't', 'u')
```

Một đối tượng khả lặp đơn lẻ sẽ được thêm từng phần tử một:

```python
>>> multiple_elements_list = tuple(["Parrot", "Bird", 334782])
("Parrot", "Bird", 334782)

>>> multiple_elements_set = tuple({2, 3, 5, 7, 11})
(2,3,5,7,11)
```

<a id="declaring-a-tuple-as-a-literal-"></a>
#### Khai báo tuple dạng _literal_:

Vì hàm khởi tạo `tuple(<iterable>)` chỉ nhận _iterable_ (hoặc không nhận gì) làm đối số, việc tạo một tuple có một phần tử sẽ dễ dàng hơn nhiều nếu dùng cách khai báo literal.

```python
>>> no_elements = ()
()

>>> one_element = ("Guava",)
("Guava",)
```

Các cấu trúc dữ liệu lồng nhau có thể được đưa vào làm phần tử của `tuple`, bao gồm cả các `tuples` khác:

```python
>>> nested_data_structures = ({"fish": "gold", "monkey": "brown", "parrot" : "grey"}, ("fish", "mammal", "bird"))
({"fish": "gold", "monkey": "brown", "parrot" : "grey"}, ("fish", "mammal", "bird"))

>>> nested_data_structures_1 = (["fish", "gold", "monkey", "brown", "parrot", "grey"], ("fish", "mammal", "bird"))
(["fish", "gold", "monkey", "brown", "parrot", "grey"], ("fish", "mammal", "bird"))
```

<a id="tuple-concatenation"></a>
## Nối tuple

Bạn có thể nối các tuple bằng toán tử cộng `+`; thao tác này sẽ unpacking từng `tuple` và tạo ra một `tuple` mới đã gộp.

```python
>>> new_via_concatenate = ("George", 5) + ("cat", "Tabby")
("George", 5, "cat", "Tabby")

#likewise, using the multiplication operator * is the equivalent of using + n times
>>> first_group = ("cat", "dog", "elephant")

>>> multiplied_group = first_group * 3
('cat', 'dog', 'elephant', 'cat', 'dog', 'elephant', 'cat', 'dog', 'elephant')
```

<a id="accessing-elements-inside-a-tuple"></a>
## Truy cập phần tử bên trong tuple

Các phần tử bên trong một `tuple` có thể được truy cập qua _ký pháp ngoặc vuông_ bằng chỉ số `0-based index` tính từ trái sang hoặc `-1-based index` tính từ phải sang.

```python
student_info = ("Alyssa", "grade 3", "female", 8 )

#gender is at index 2 or index -2
>>> student_gender = student_info[2]
'female'

>>> student_gender = student_info[-2]
'female'

#name is at index 0 or index -4
>>> student_name = student_info[0]
Alyssa

>>> student_name = student_info[-4]
Alyssa
```

<a id="iterating-over-a-tuples-elements"></a>
## Lặp qua các phần tử của tuple

Các phần tử bên trong một `tuple` có thể được _lặp qua_ trong vòng lặp bằng cú pháp `for item in <tuple>`.
Nếu cần cả chỉ số và giá trị, bạn có thể dùng `for index, item in enumerate(<tuple>)`.

```python
>>> student_info = ("Alyssa", "grade 3", "female", 8 )
>>> for item in student_info:
...   print(item)

...
Alyssa
grade 3
female
8

>>> for index, item in enumerate(student_info):
...  print("Index is: " + str(index) + ", value is: " + str(item) +".")

...
Index is: 0, value is: Alyssa.
Index is: 1, value is: grade 3.
Index is: 2, value is: female.
Index is: 3, value is: 8.
```

<a id="checking-membership-in-a-tuple"></a>
## Kiểm tra thành viên trong tuple

Toán tử `in` có thể được dùng để kiểm tra xem một phần tử có nằm trong `tuple` hay không.

```python
>>> multiple_elements_list = tuple(["Parrot", "Bird", 334782])
("Parrot", "Bird", 334782)

>>> "Parrot" in multiple_elements_list
True
```

[common sequence operations]: https://docs.python.org/3/library/stdtypes.html#common-sequence-operations
[mutable sequence operations]: https://docs.python.org/3/library/stdtypes.html#mutable-sequence-types
[tuple]: https://docs.python.org/3/library/stdtypes.html#tuple
