<a id="generators"></a>
# Generator

Một `generator` là một hàm hoặc biểu thức (*expression*) trả về một loại [iterator][iterator] đặc biệt gọi là [`generator iterator`][generator-iterator].
`Generator-iterator` có tính [đánh giá trễ][lazy iterator]: chúng không lưu trữ các giá trị `values` trong bộ nhớ, mà _sinh ra_ các giá trị khi cần.

Một hàm generator trông giống như mọi hàm khác, nhưng chứa một hoặc nhiều [biểu thức yield][yield expression].
Mỗi câu lệnh (*statement*) `yield` sẽ tạm dừng việc thực thi mã và lưu lại trạng thái thực thi hiện tại (_bao gồm tất cả các biến cục bộ và câu lệnh `try`_).
Khi generator tiếp tục chạy, nó khôi phục lại trạng thái từ điểm tạm dừng — khác với các hàm thông thường vốn được đặt lại sau mỗi lần gọi.


<a id="constructing-a-generator"></a>
## Khởi tạo một generator

Các generator được khởi tạo rất giống với các hàm có vòng lặp hoặc đệ quy khác, nhưng bắt buộc phải có [biểu thức `yield`](#the-yield-expression), phần mà chúng ta sẽ tìm hiểu kỹ hơn ở bên dưới.

Một ví dụ là hàm trả về bình phương của các số từ một danh sách cho trước.
Với cách viết hiện tại, toàn bộ dữ liệu đầu vào phải được xử lý xong trước khi bất kỳ giá trị nào được trả về:

```python
>>> def squares(list_of_numbers):
...     squares = []
...     for number in list_of_numbers:
...         squares.append(number ** 2)
...     return squares
```

Bạn có thể chuyển hàm đó thành một generator như sau:

```python
>>> def squares_generator(list_of_numbers):
...     for number in list_of_numbers:
...         yield number ** 2
```

Lý do của cách làm này là bạn nên dùng generator khi không cần tạo ra tất cả các giá trị _cùng một lúc_.
Điều này giúp tiết kiệm bộ nhớ và năng lực xử lý, vì chỉ có giá trị bạn _đang thao tác_ mới được tính toán.


<a id="using-a-generator"></a>
## Sử dụng một generator

Generator có thể được dùng thay cho hầu hết các đối tượng khả lặp (*iterable*) (`iterables`) trong Python.
Điều này bao gồm các _hàm_ hoặc _đối tượng_ yêu cầu một `iterable`/`iterator` làm đối số (*argument*).

Để sử dụng generator `squares_generator()`:

```python
>>> squared_numbers = squares_generator([1, 2, 3, 4])

>>> for square in squared_numbers:
...     print(square)
...
1
4
9
16
```

Các giá trị bên trong một `generator` cũng có thể được tạo ra hoặc truy cập thông qua hàm `next()`.
`next()` gọi method `__next__()` của một đối tượng generator-iterator để "tiến tới" hoặc đánh giá mã nguồn đến biểu thức `yield` tiếp theo, rồi "nhả" (yield) hoặc trả về một giá trị:

```python
>>> squared_numbers = squares_generator([1, 2])

>>> next(squared_numbers)
1
>>> next(squared_numbers)
4
```

Khi một `generator-iterator` đã được duyệt hết và không còn giá trị nào để trả về, nó sẽ ném ra lỗi `StopIteration`.

```python
>>> next(squared_numbers)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
StopIteration
```


~~~~exercism/note

Generator-iterator là một tập con đặc biệt của [iterator][iterator].
`Iterators` là cơ chế/giao thức cho phép lặp qua các _iterable_.
Generator-iterator và các iterator được trả về bởi những [`iterables`][iterables] phổ biến trong Python hoạt động rất giống nhau, nhưng có một vài điểm khác biệt quan trọng cần lưu ý:

- Chúng được _[đánh giá trễ][lazy evaluation]_; việc lặp chỉ đi _một chiều_ và không thể "lùi lại" giá trị trước đó.
- Chúng bị _tiêu thụ dần_ khi bạn lặp qua các giá trị trả về; không thể đặt lại hay lưu giữ trong bộ nhớ.
- Chúng không thể sắp xếp và không thể đảo ngược.
- Chúng không phải là kiểu chuỗi thứ tự (sequence type), và _không có_ chỉ số `indexes`.
  Bạn không thể tham chiếu đến giá trị trước hoặc sau bằng phép cộng hay trừ, và không thể dùng ký pháp ngoặc vuông (`[]`) hoặc slicing.
- Chúng không thể dùng với hàm `len()`, vì chúng không có độ dài.
- Chúng có thể là _hữu hạn_ hoặc _vô hạn_ — hãy cẩn thận khi thu thập tất cả các giá trị từ một `generator-iterator` _vô hạn_!

[iterator]: https://docs.python.org/3.11/glossary.html#term-iterator
[iterables]: https://wiki.python.org/moin/Iterator
[lazy evaluation]: https://en.wikipedia.org/wiki/Lazy_evaluation
~~~~


<a id="the-yield-expression"></a>
## Biểu thức yield

[Biểu thức yield][yield expression] rất giống với biểu thức `return`.
_Khác với_ biểu thức `return`, `yield` nhả giá trị về cho bên gọi tại một _thời điểm cụ thể_, tạm dừng việc đánh giá/trả về các giá trị tiếp theo cho đến khi chúng được yêu cầu.
Khi `yield` được đánh giá, nó tạm dừng thực thi hàm bao ngoài và trả về giá trị của hàm _tại thời điểm đó_.
Hàm đó sau đó vẫn _nằm trong scope_, và khi `__next__()` được gọi, quá trình thực thi lại tiếp tục cho đến khi gặp `yield` lần nữa.


~~~~exercism/note
Nghiêm cấm sử dụng biểu thức `yield` bên ngoài hàm.
~~~~

```python
>>> def infinite_sequence():
...     current_number = 0
...     while True:
...         yield current_number
...         current_number += 1

>>> lets_try = infinite_sequence()
>>> lets_try.__next__()
0
>>> lets_try.__next__()
1
```


<a id="why-create-a-generator"></a>
## Tại sao nên tạo generator?

Generator rất hữu ích trong nhiều ứng dụng.

Khi làm việc với một tập hợp giá trị có thể rất lớn, bạn thường không muốn nạp toàn bộ chúng vào bộ nhớ.
Bạn có thể dùng generator để xử lý dữ liệu lớn từng phần một, giúp tiết kiệm bộ nhớ và cải thiện hiệu năng.

Generator cũng rất hữu ích khi một quy trình hoặc phép tính trở nên _phức tạp_, _tốn kém_, hoặc _vô hạn_:

```python
>>> def infinite_sequence():
...     current_number = 0
...     while True:
...         yield current_number
...         current_number += 1
```

Giờ đây, mỗi khi `__next__()` được gọi trên đối tượng `infinite_sequence`, nó sẽ trả về _số trước đó_ + 1.


[generator-iterator]: https://docs.python.org/3.11/glossary.html#term-generator-iterator
[iterator]: https://docs.python.org/3.11/glossary.html#term-iterator
[lazy iterator]: https://en.wikipedia.org/wiki/Lazy_evaluation
[yield expression]: https://docs.python.org/3.11/reference/expressions.html#yield-expressions
