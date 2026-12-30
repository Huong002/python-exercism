# Giới thiệu

## Lập trình hướng đối tượng trong Python

Nếu bạn quen lập trình theo phong cách [hàm][functional], [khai báo][declarative], hoặc [mệnh lệnh][imperative], việc chuyển sang [lập trình hướng đối tượng][oop] (OOP) có thể sẽ hơi lạ lẫm.
Hướng tiếp cận OOP yêu cầu lập trình viên mô hình hoá bài toán thành một hoặc nhiều đối tượng (`objects`) tương tác với nhau, lưu giữ trạng thái và thao tác trên dữ liệu.
Đối tượng có thể đại diện cho các thực thể trong thế giới thực (_như xe hơi hoặc mèo_) — hoặc các khái niệm trừu tượng hơn (_như số nguyên, phương tiện giao thông, hoặc động vật có vú_).
Mỗi đối tượng trở thành một thực thể (*instance*) duy nhất trong bộ nhớ máy tính và đại diện cho một phần của mô hình tổng thể.

## Lớp (Class)

`Classes` (các lớp) là định nghĩa của những kiểu đối tượng mới, và là khuôn mẫu để tạo ra các `instances` (thực thể) mới của đối tượng.
Chúng thường gói gọn dữ liệu cùng với mã nguồn hoặc các hàm thao tác trên dữ liệu đó.
Theo nghĩa này, lớp là _bản thiết kế_ hoặc tập hợp chỉ dẫn dùng để xây dựng và sử dụng nhiều đối tượng cùng kiểu.
Một chương trình phức tạp có thể có nhiều lớp, mỗi lớp tạo ra nhiều loại đối tượng khác nhau.
Quá trình tạo một đối tượng từ một lớp được gọi là `instantiation` (_hoặc khởi tạo thực thể của lớp_).

Định nghĩa một lớp trong Python rất đơn giản:

```python
class MyClass:
    # Class body goes here
```

### Thuộc tính của lớp (Class Attributes)

Các trường của lớp (_còn gọi là `properties`, `attributes`, `data members`, hoặc `variables`_) có thể được thêm vào phần thân của lớp:

```python
class MyClass:
    number = 5
    string = "Hello!"
```

Một thực thể (_đối tượng_) của `MyClass` có thể được tạo và gán cho một tên bằng cách [_gọi_][calling] lớp đó (_tương tự như cách gọi hàm_):

```python
>>> new_object = MyClass()

# Class is instantiated and resulting object is bound to the "new_object" name.
# Note: the object address 'at 0x15adc55b0' will vary by computer.
>>> new_object
<__main__.MyClass at 0x15adc55b0>
```

`Class attributes` (thuộc tính của lớp) được dùng chung cho mọi đối tượng (_hoặc thực thể_) tạo từ lớp đó, và có thể truy cập qua [`dot notation`][dot notation] — một dấu `.` đặt sau tên đối tượng và trước tên attribute:

```python
>>> new_object = MyClass()

# Accessing the class attribute "number" via dot-notation.
>>> new_object.number
5

# Accessing the class attribute "string" via dot-notation.
>>> new_object.string
'Hello!'

# Instantiating an additional object and binding it to the "second_new_object" name.
>>> second_new_object = MyClass()

>>> second_new_object
# Note: the object address "at 0x15ad99970" will vary by computer.
<__main__.MyClass at 0x15ad99970>

# Second_new_object shares the same class attributes as new_object.
>>> new_object.number == second_new_object.number
True
```

Thuộc tính của lớp được định nghĩa ngay trong thân lớp, trước bất kỳ method nào khác.
Chúng thuộc sở hữu của lớp — cho phép dùng chung giữa các thực thể của lớp.
Vì các attribute này được dùng chung, giá trị của chúng có thể được truy cập và chỉnh sửa _trực tiếp_ từ lớp.
Việc thay đổi giá trị của thuộc tính lớp sẽ thay đổi giá trị đó _**đối với tất cả đối tượng được khởi tạo từ lớp**_:

```python
>>> obj_one = MyClass()
>>> obj_two = MyClass()

# Accessing a class attribute from an object.
>>> obj_two.number
5

# Accessing the class attribute from the class itself.
>>> MyClass.number
5

# Modifying the value of the "number" class attribute.
>>> MyClass.number = 27

# Modifying the "number" class attribute changes the "number" attribute for all objects.
>>> obj_one.number
27

>>> obj_two.number
27
```

Việc có một loạt đối tượng luôn đồng bộ dữ liệu với nhau thường không hữu ích lắm.
May mắn là các đối tượng tạo từ lớp có thể được tuỳ biến với `instance attributes` (_hoặc thuộc tính thực thể, biến, hoặc trường_) riêng của chúng.
Đúng như tên gọi, thuộc tính thực thể là riêng biệt đối với từng đối tượng và có thể được sửa đổi độc lập.


## Tuỳ biến khởi tạo đối tượng với `__init__()`

["dunder method"][dunder] đặc biệt (_viết tắt của "double underscore method"_) `__init__()` được dùng để tuỳ biến các thực thể của lớp, và có thể dùng để khởi tạo các `instance attributes` hoặc `properties` cho đối tượng.
Vì vai trò khởi tạo thuộc tính thực thể, `__init__()` còn được gọi là `class constructor` (hàm tạo) hoặc `initializer` (hàm khởi tạo).
`__init__()` nhận một tham số (*parameter*) bắt buộc tên là `self`, trỏ tới đối tượng vừa được tạo hoặc khởi tạo.
Dữ liệu cho các thuộc tính thực thể có thể được truyền vào làm đối số (*argument*) của `__init__()`, ngay sau tham số `self`.

Bên dưới, `MyClass` giờ đây có các thuộc tính thực thể tên là `location_x` và `location_y`.
Như bạn có thể thấy, hai attribute này được gán lần lượt bằng phần tử ở chỉ số thứ nhất và thứ hai của đối số `location` (_một `tuple`_) truyền vào `__init__()`.
Các attribute `location_x` và `location_y` của thực thể sẽ được khởi tạo mỗi khi bạn tạo một đối tượng mới từ lớp:

```python
class MyClass:
    # These are class attributes, variables, or fields.
    number = 5
    string = "Hello!"

    # This is the class "constructor", with a "location" parameter that is a tuple.
    def __init__(self, location):

        # This is an instance or object property, attribute, or variable.
        # Note that we are unpacking the tuple argument into two separate instance variables.
        self.location_x = location[0]
        self.location_y = location[1]

# Create a new object "new_object_one", with object property (1, 2).
>>> new_object_one = MyClass((1, 2))

# Create a second new object "new_object_two" with object property (-8, -9).
>>> new_object_two = MyClass((-8, -9))

# Note that new_object_one.location_x and new_object_two.location_x two different values.
>>> new_object_one.location_x
1

>>> new_object_two.location_x
-8
```

Lưu ý rằng bạn chỉ cần truyền một đối số khi khởi tạo `MyClass` ở trên — Python sẽ tự động truyền `self` khi lớp được gọi.


## Phương thức (Method)

Một `method` là một hàm (`function`) gắn với chính lớp đó (_được gọi là [class method][class method], sẽ được giới thiệu trong bài tập sau_) hoặc gắn với một _thực thể_ của lớp (đối tượng).
Các method thao tác trên một đối tượng (thực thể) cần được định nghĩa với `self` là tham số đầu tiên.
Sau đó bạn có thể định nghĩa phần còn lại của các tham số giống như với một hàm "bình thường" không gắn với đối tượng:

```python
class MyClass:
    number = 5
    string = "Hello!"

    # Class constructor.
    def __init__(self, location):
        # Instance properties
        self.location_x = location[0]
        self.location_y = location[1]

    # Instance method. Note "self" as first parameter.
    def change_location(self, amount):
        self.location_x += amount
        self.location_y += amount
        return self.location_x, self.location_y
```

Giống như khi truy cập attribute, để gọi một method bạn chỉ cần đặt dấu `.` sau tên đối tượng và trước tên method.
Khi gọi method, bạn không cần truyền bản sao của đối tượng làm tham số đầu tiên — Python tự động điền `self`:

```python
class MyClass:
    number = 5
    string = "Hello!"

    def __init__(self, location):
        self.location_x = location[0]
        self.location_y = location[1]

    def change_location(self, amount):
        self.location_x += amount
        self.location_y += amount
        return self.location_x, self.location_y

# Make a new test_object with location (3,7)
>>> test_object = MyClass((3,7))
>>> (test_object.location_x, test_object.location_y)
(3,7)

# Call change_location to increase location_x and location_y by 7.
>>> test_object.change_location(7)
(10, 14)
```

Thuộc tính lớp có thể được truy cập từ bên trong các instance method theo cùng cách như khi truy cập từ bên ngoài lớp:

```python
class MyClass:
    number = 5
    string = "Hello!"

    def __init__(self, location):
        self.location_x = location[0]
        self.location_y = location[1]

    # Alter instance variable location_x and location_y
    def change_location(self, amount):
        self.location_x += amount
        self.location_y += amount
        return self.location_x, self.location_y

    # Alter class variable number for all instances from within an instance.
    def increment_number(self):
        # Increment the 'number' class variable by 1.
        MyClass.number += 1


>>> test_object_one = MyClass((0,0))
>>> test_object_one.number
5

>>> test_object_two = MyClass((13, -3))
>>> test_object_two.increment_number()
>>> test_object_one.number
6
```

## Giữ chỗ hoặc tạo khung triển khai với `pass`

Trong các bài tập khái niệm trước và các file mẫu của bài tập thực hành, bạn đã thấy từ khoá `pass` được dùng trong thân hàm để thay cho mã nguồn thực tế.
Từ khoá `pass` là một phần giữ chỗ hợp lệ về mặt cú pháp — nó ngăn Python báo lỗi cú pháp khi gặp định nghĩa hàm hoặc lớp trống.
Về cơ bản, đây là cách để báo với trình thông dịch (*interpreter*) Python rằng: "Đừng lo! Tôi _sẽ_ viết mã ở đây sau, chỉ là bây giờ chưa làm thôi."

```python
class MyClass:
    number = 5
    string = "Hello!"

    def __init__(self, location):
        self.location_x = location[0]
        self.location_y = location[1]

    # Alter instance variable location_x and location_y
    def change_location(self, amount):
        self.location_x += amount
        self.location_y += amount
        return  self.location_x, self.location_y

    # Alter class variable number for all instances
    def increment_number(self):
        # Increment the 'number' class variable by 1.
        MyClass.number += 1

    # This will compile and run without error, but has no current functionality.
    def pending_functionality(self):
       # Stubbing or placholding the body of this method.
       pass
```

[calling]: https://www.pythonmorsels.com/topics/calling-a-function
[class method]: https://stackoverflow.com/questions/17134653/difference-between-class-and-instance-methods
[dunder]: https://mathspp.com/blog/pydonts/dunder-methods
[imperative]: https://en.wikipedia.org/wiki/Imperative_programming
[declarative]: https://en.wikipedia.org/wiki/Declarative_programming
[oop]: https://www.digitalocean.com/community/tutorials/how-to-construct-classes-and-define-objects-in-python-3
[functional]: https://en.wikipedia.org/wiki/Functional_programming
[dot notation]: https://stackoverflow.com/questions/45179186/understanding-the-dot-notation-in-python
