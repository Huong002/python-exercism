# Giới thiệu

[`function`][function] là cách đóng gói code để có thể gọi theo tên từ một hoặc nhiều nơi trong chương trình.
Hàm được dùng để thực hiện các tác vụ cụ thể và lặp đi lặp lại.

Chặt chẽ hơn: hàm là bất kỳ đối tượng (*object*) Python nào có thể áp dụng thao tác [`function call`][calls] (gọi hàm).
Một hàm có thể được dùng để [`return`][return] một hoặc nhiều giá trị từ kết quả của các phép toán, hoặc dùng cho một hay nhiều [`side effects`][side effects] (tác dụng phụ).
Nếu một hàm không chỉ định giá trị trả về, nó vẫn sẽ trả về `None`.

Dưới đây là ví dụ về một hàm có tác dụng phụ:

```python
>>> def hello():
...     print("Hello")
...
>>> hello()
Hello

```

Trong ví dụ trên, từ khoá [`def`][def] được dùng để báo hiệu phần bắt đầu định nghĩa hàm.
`hello` là tên hàm.
Cặp ngoặc đơn trống biểu thị rằng không có giá trị nào được truyền vào hàm.
Thân hàm chỉ gồm một câu lệnh (*statement*) `print("Hello")`.
`print` cũng là một hàm.
`"Hello"` trong cặp ngoặc đơn của hàm `print` được gọi là một đối số ([`argument`][arguments]).
Hàm `print` dùng đối số đó để biết cần in gì.
Lưu ý rằng thân hàm được thụt lề (*indentation*).
Thụt lề rất quan trọng vì Python dựa vào đó để biết khối code kết thúc ở đâu.
Thân hàm kết thúc ở cuối chương trình hoặc ngay trước dòng code tiếp theo _không_ được thụt lề.
Vì `hello()` không chỉ định giá trị `return`, nó thực thi tác dụng phụ là gọi `print()`, rồi trả về `None`.
Cuối cùng, chúng ta gọi hàm bằng tên hàm kèm cặp ngoặc đơn để báo cho trình thông dịch (*interpreter*) Python rằng đây là một tên có thể _gọi được_.

Dưới đây là ví dụ về một hàm có giá trị trả về:

```python
>>> def hello():
...     return "Hello"
... 
print(hello())
Hello

```

Thân của hàm này đã được đổi từ _gọi_ `print` sang _trả về_ `string` "Hello".
Cuối cùng, code vẫn in ra `"Hello"`, nhưng tác dụng phụ xảy ra ở _nơi gọi hàm_ thay vì bên trong hàm `hello`.
Nếu bỏ cặp ngoặc đơn khi gọi hàm `hello` (ví dụ: `print(hello)`), thì `print` sẽ xuất ra nội dung dạng như:

```
<function hello at 0x0000026E18E93E20>
```

Điều quan trọng là ngay cả khi hàm không nhận đối số nào (_tức là không có tham số_), bạn vẫn phải dùng cặp ngoặc đơn trống để _gọi_ đúng cách.
Điều này khác với ngôn ngữ như Ruby, nơi không bắt buộc phải có ngoặc đơn trống khi gọi hàm không đối số.

Một hàm có thể định nghĩa không hoặc nhiều tham số ([`parameters`][parameters]).
Tham số định nghĩa những đối số nào mà hàm chấp nhận.

Dưới đây là ví dụ về một hàm nhận một đối số:

```python
>>> def hello(name):
...     return f"Hello, {name}"
... 
>>> print(hello("Bob"))
Hello, Bob

```

Tham số được định nghĩa là `name`.
`"Bob"` là đối số mà chương trình truyền vào hàm `hello`.
Hàm _trả về_ `string` "Hello, Bob".

Điều gì xảy ra nếu ai đó gọi `hello` mà không truyền đối số?
Chương trình sẽ ném lỗi:

```python
print(hello())
Traceback (most recent call last):

  Input In in <line: 1>
    print(hello())

TypeError: hello() missing 1 required positional argument: 'name'
```

Nếu không muốn chương trình báo lỗi khi thiếu đối số (_mà muốn cho phép nơi gọi không cần truyền_), chúng ta có thể định nghĩa [đối số mặc định][default arguments].
Đối số mặc định xác định giá trị sẽ dùng nếu thiếu đối số khi gọi hàm.

Dưới đây là ví dụ về một hàm có đối số mặc định:

```python
>>> def hello(name="you"):
...     return f"Hello, {name}"
... 
>>> print(hello())
Hello, you

```

Tham số `name` được gán đối số mặc định là `"you"`, nên chương trình xuất ra `Hello, you` nếu không được truyền đối số `name`.

Để tìm hiểu thêm về đối số của hàm, hãy xem khái niệm [function arguments][function arguments].


[arguments]: https://www.w3schools.com/python/gloss_python_function_arguments.asp
[calls]: https://docs.python.org/3/reference/expressions.html#calls
[def]: https://www.geeksforgeeks.org/python-def-keyword/
[default arguments]: https://www.geeksforgeeks.org/default-arguments-in-python/
[function arguments]: https://exercism.org/tracks/python/concepts/function-arguments
[function]: https://docs.python.org/3/glossary.html#term-function
[parameters]: https://www.codecademy.com/learn/flask-introduction-to-python/modules/learn-python3-functions/cheatsheet
[return]: https://www.geeksforgeeks.org/python-return-statement/
[side effects]: https://python.plainenglish.io/side-effects-in-python-a50caad1169
