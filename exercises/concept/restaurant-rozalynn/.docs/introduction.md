<a id="introduction"></a>
# Giới thiệu

Trong Python, `None` thường được dùng để biểu thị sự vắng mặt của một giá trị — một chỗ giữ chỗ (placeholder) để định nghĩa một biến, đối tượng, hoặc đối số (*argument*) mang giá trị `null` (rỗng).

Nếu bạn từng nghe nói đến hoặc sử dụng kiểu `NULL` hay `nil` trong một ngôn ngữ lập trình khác, cách dùng `None` trong Python sẽ rất quen thuộc với bạn.
`None` giúp bạn khai báo các biến hoặc đối số hàm mà bạn chưa có giá trị.
Sau đó, chúng có thể được gán lại các giá trị cụ thể khi cần thiết.

```python
a = None
print(a)
#=> None
type(a)
#=> <class 'NoneType'>

# Adding a Default Argument with `None`
def add_to_todos(new_task, todo_list=None):
  if todo_list is None:
    todo_list = []
    todo_list.append(new_task)
  return todo_list

```

`None` sẽ được đánh giá là `False` khi dùng trong câu lệnh kiểm tra điều kiện, nên nó rất hữu ích để kiểm tra sự "có mặt" hoặc "vắng mặt" của một giá trị — _bất kỳ_ giá trị nào.
Đây là một mẫu thường gặp khi một hàm hoặc quy trình có thể trả về đối tượng lỗi hoặc thông báo lỗi.

```python
a = None
if a: #=> a will be evaluated to False when its used in a conditional check.
    print("This will not be printed")
```
