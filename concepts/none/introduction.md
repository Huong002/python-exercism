# Giới thiệu

Trong Python, `None` thường được dùng để biểu diễn sự vắng mặt của một giá trị — một chỗ giữ sẵn để định nghĩa biến, đối tượng hoặc đối số `null` (rỗng).

Nếu bạn đã từng nghe qua hoặc sử dụng kiểu `NULL` hay `nil` trong một ngôn ngữ lập trình khác, thì cách dùng `None` này trong Python sẽ rất quen thuộc với bạn.
`None` giúp bạn khai báo các biến hoặc đối số hàm mà bạn chưa có giá trị cụ thể.
Sau đó, chúng có thể được gán lại thành những giá trị cụ thể khi cần:


```python
a = None
print(a)
#=> None

type(a)
#=> <class 'NoneType'>

# Adding a default argument with `None`
def add_to_todos(new_task, todo_list=None):
    if todo_list is None:
        todo_list = []  
    todo_list.append(new_task)
     
  return todo_list
```

`None` sẽ được đánh giá là `False` khi dùng trong câu lệnh kiểm tra điều kiện, nên nó rất hữu ích để xác thực sự "có mặt" hay "vắng mặt" của một giá trị — _bất kỳ_ giá trị nào — một mẫu thường gặp khi một hàm hoặc tiến trình có thể trả về `error`, `object` hoặc một thông báo.

```python
a = None
if a: #<-- a will be evaluated to False when it is used in a conditional check.
    print("This will not be printed")
```
