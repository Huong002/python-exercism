# Giới thiệu

`Classes` kết hợp dữ liệu với hành vi.
Các lớp được dùng để tạo ra các bản sao hoặc `instances` của dữ liệu và hành vi đã được đóng gói, thường gọi là `objects`.
Đối tượng có thể đại diện cho các thực thể trong thế giới thực (_chẳng hạn như ô tô hoặc mèo_) — hoặc các khái niệm trừu tượng hơn (_chẳng hạn như số nguyên, phương tiện hoặc động vật có vú_).
Lớp là thành phần cốt lõi của phương pháp [lập trình hướng đối tượng][oop] (OOP), yêu cầu lập trình viên tư duy mô hình hoá bài toán thành một hoặc nhiều đối tượng tương tác với nhau, lưu giữ trạng thái và thao tác trên dữ liệu.

## Lớp

Lớp là định nghĩa của các _kiểu đối tượng_ mới, từ đó tạo ra các `instances` mới của đối tượng.
Chúng thường gom dữ liệu (_được gọi là `fields`, `attributes`, `properties`, `data members` hoặc `variables`_) cùng với mã nguồn hoặc hàm (_được gọi là `methods`_) thao tác trên dữ liệu đó.
Theo nghĩa này, một lớp là _bản thiết kế_ hoặc tập hợp chỉ dẫn để tạo và sử dụng nhiều đối tượng cùng kiểu.
Một chương trình phức tạp có thể có nhiều lớp, mỗi lớp tạo ra nhiều loại đối tượng khác nhau.
Quá trình xây dựng và tuỳ chỉnh một đối tượng từ một lớp được gọi là `instantiation` (_hay tạo một instance của lớp_).

Định nghĩa một lớp trong Python rất đơn giản:

```python
class MyClass:
    # Class body goes here
```

### Thuộc tính lớp

Các trường dữ liệu của lớp (_còn được gọi là property, attribute, data member hoặc biến_) có thể được thêm vào phần thân của lớp.

```python
class MyClass:
    number = 5
    string = "Hello!"
```

Bạn có thể tạo một instance (_đối tượng_) của `MyClass` và gán nó cho một tên:

```python
>>> new_object = MyClass()

# Class is instantiated and resulting object is bound to the "new_object" name (variable).
# Note: the object address 'at 0x15adc55b0' will vary by computer.
>>> new_object
<__main__.MyClass at 0x15adc55b0>
```

`Class attributes` được chia sẻ giữa tất cả các đối tượng (_hay instance_) tạo ra từ cùng một lớp và có thể truy cập bằng [`dot notation`][dot notation] — một dấu `.` đặt sau tên đối tượng và trước tên attribute:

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
<__main__.MyClass at 0x15ad99970>

# Second_new_object shares the same class attributes as new_object.
>>> new_object.number == second_new_object.number
True
```

Thuộc tính lớp được định nghĩa ngay trong thân lớp, trước bất kỳ method nào khác.
Chúng thuộc về lớp nên có thể được chia sẻ giữa các instance.
Vì các attribute này dùng chung cho tất cả instance của lớp, giá trị của chúng có thể được truy cập và chỉnh sửa trực tiếp từ lớp.
Thay đổi giá trị của thuộc tính lớp sẽ làm thay đổi giá trị _**đối với tất cả đối tượng được khởi tạo từ lớp đó**_:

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
May mắn là các đối tượng tạo ra từ lớp có thể được tuỳ chỉnh với `instance attributes` riêng (_hay property, biến hoặc trường dữ liệu riêng của instance_).
Đúng như tên gọi, thuộc tính instance là duy nhất đối với từng đối tượng và có thể chỉnh sửa độc lập.

## Tuỳ chỉnh khởi tạo đối tượng với `__init__()`

["dunder method"][dunder] đặc biệt (_viết tắt của "double underscore method"_) `__init__()` được dùng để tuỳ chỉnh các instance của lớp và khởi tạo các attribute hoặc property của instance cho đối tượng.
Vì đảm nhận vai trò khởi tạo thuộc tính instance, `__init__()` còn được gọi là `class constructor` hoặc `initializer`.
`__init__()` nhận một tham số (*parameter*) bắt buộc là `self`, dùng để tham chiếu đến đối tượng vừa được tạo.
Dữ liệu cho các attribute hoặc property của instance có thể được truyền vào làm đối số (*argument*) của `__init__()`, ngay sau tham số `self`.

Ở ví dụ bên dưới, `MyClass` giờ có hai thuộc tính instance là `location_x` và `location_y`.
Như bạn thấy, hai attribute này được gán lần lượt bằng phần tử ở chỉ số đầu tiên và thứ hai của đối số `location` (_một tuple_) truyền vào `__init__()`.
Hai attribute `location_x` và `location_y` của instance giờ sẽ được khởi tạo mỗi khi bạn khởi tạo lớp và tạo ra một đối tượng:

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

Lưu ý rằng bạn chỉ cần truyền một đối số khi khởi tạo `MyClass` ở trên — Python tự động truyền `self` khi lớp được gọi.

~~~~exercism/advanced
Một cách khác để tạo biến instance là truy cập biến lớp thông qua một đối tượng rồi gán cho nó một giá trị mới:

```python
>>> obj_one = MyClass()
>>> obj_two = MyClass()
>>> MyClass.string
'Hello!'

>>> obj_two.string = "Hi!"
>>> obj_two.string
'Hi!'

>>> obj_one.string
'Hello!'
```

Bây giờ, hãy xem điều gì xảy ra khi biến lớp thay đổi:

```python
>>> MyClass.string = "World!"
>>> obj_two.string

# obj_two.string has not changed
'Hi!'

>>> obj_one.string

# obj_one.string changed
'World!'
```

Attribute `string` giờ là một _biến instance_ đối với `obj_two`, nhưng vẫn là _biến lớp_ đối với `obj_one`.

Bạn cũng có thể làm điều này ngay bên trong lớp:

```python
class Demo:
    new_var = 3

    def add_two(self):
        self.new_var += 2
```

Ngay khi `<object>.add_two()` được gọi và câu lệnh `self.new_var += 2` được thực thi, `new_var` chuyển từ biến lớp thành một biến instance cùng tên.

Cách này có thể hữu ích trong lúc khởi tạo khi mọi instance của lớp đều cần một số attribute bắt đầu với cùng giá trị.
Tuy nhiên, biến instance đó sẽ [_che khuất_ (*shadow*)](https://oznetnerd.com/2017/07/17/python-shadowing/) biến lớp, khiến bạn không thể truy cập biến lớp từ instance đã che khuất nó.
Do đó, việc thiết lập thuộc tính instance trong method `__init__()` bằng `self.<attribute>` thường an toàn và rõ ràng hơn.
~~~~

## Method

Một `method` là một `function` được gắn với chính lớp đó (_gọi là [class method][class method], sẽ được thảo luận sâu hơn trong một bài tập sau_) hoặc với một _instance_ của lớp (đối tượng).
Các method thao tác trên một đối tượng hoặc instance cần khai báo `self` làm tham số đầu tiên.
Sau đó bạn có thể khai báo các tham số còn lại giống như một hàm "bình thường" không gắn với lớp.
Các method thao tác trên lớp cần được đánh dấu bằng decorator `@classmethod` và (_theo quy ước_) có `cls` làm tham số đầu tiên.
Bạn gọi class method trực tiếp trên lớp mà không cần tạo đối tượng từ lớp đó trước.

```python
class MyClass:
    number = 5
    string = "Hello!"

    # Class constructor.
    def __init__(self, location):

        # Instance properties
        self.location_x = location[0]
        self.location_y = location[1]

    # Class method. Uses the @classmethod decorator, and cls as the first parameter.
    # Can be called without first making an instance of the class.
    @classmethod
    def change_string(cls, new_string):
        #Class attributes are referred to with cls.
        cls.string = new_string
        return cls.string

    # Instance method.  Note "self" as first parameter.
    def change_location(self, amount):
        self.location_x += amount
        self.location_y += amount
        return self.location_x, self.location_y
```

Giống như khi truy cập attribute, việc gọi một method cũng đơn giản bằng cách đặt dấu `.` sau tên đối tượng và trước tên method.
Khi gọi, bạn không cần truyền bản sao của đối tượng làm tham số đầu tiên — Python tự động điền `self`:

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

Bạn có thể truy cập thuộc tính lớp từ bên trong instance method theo cùng cách như khi truy cập từ bên ngoài lớp:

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

## Tạo khung giữ chỗ cho mã nguồn với `pass`

Trong các bài tập khái niệm và khung bài thực hành trước, bạn đã thấy từ khoá `pass` được dùng trong thân hàm để thay cho mã nguồn thực tế.

Từ khoá `pass` là một chỗ giữ chỗ hợp lệ về mặt cú pháp — nó ngăn Python báo lỗi cú pháp khi gặp định nghĩa hàm hoặc lớp trống.
Về cơ bản, nó là cách để báo với trình thông dịch (*interpreter*) Python rằng: "Đừng lo! Tôi _sẽ_ viết mã ở đây sau, chỉ là bây giờ chưa làm thôi."

```python
class MyClass:
    number = 5
    string = "Hello!"

    def __init__(self, location):
        self.location_x = location[0]
        self.location_y = location[1]

    # Alter instance variable location_x and location_y.
    def change_location(self, amount):
        self.location_x += amount
        self.location_y += amount
        return  self.location_x, self.location_y

    # Alter class variable number for all instances.
    def increment_number(self):
        # Increment the 'number' class variable by 1.
        MyClass.number += 1

    # This will compile and run without error, but has no current functionality.
    def pending_functionality(self):
       # Stubbing or place-holding the body of this method.
       pass
```

[class method]: https://stackoverflow.com/questions/17134653/difference-between-class-and-instance-methods
[dunder]: https://mathspp.com/blog/pydonts/dunder-methods
[oop]: https://www.educative.io/blog/object-oriented-programming
[dot notation]: https://stackoverflow.com/questions/45179186/understanding-the-dot-notation-in-python
