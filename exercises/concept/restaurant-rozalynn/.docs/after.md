# Sau khi hoàn thành

Tất cả các biến được gán `None` đều trỏ đến cùng một đối tượng.
Các thực thể mới của `None` không được tạo ra, tức là `None` về bản chất thuộc kiểu Singleton.

Ví dụ, khi bạn gán 2 biến với `None`, cả hai đều trỏ đến cùng một đối tượng.

```python
a = None
b = None
a == b
#=> True
```

Python cũng sẽ trả về `None` từ một hàm chưa có giá trị `return` được khai báo, giúp bạn dễ dàng kiểm tra xem hàm đã hoàn tất mà không có lỗi hay chưa.

```python
def test_func():
    pass
test_func()
#=> returns None

def test_func2():
    return
#=> returns None
```

Đối tượng `None` là một singleton của `class` `NoneType`.
Vì vậy, khi bạn tìm kiểu của một biến được gán `None`, kết quả luôn có kiểu `NoneType`.

```python
a = None
type(a)
#=> <class 'NoneType'>
```

Khi bạn chuyển đổi một biến giữa một giá trị và `None`, về cơ bản điều đang xảy ra là việc đặt lại (*reset*) biến đó.

```python

a = [] #=> Variable 'a' is pointing to a list

a = None #=> Variable 'a' is reset to an empty state. the value of a is now absent.

```
