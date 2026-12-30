# Giới thiệu

Một `generator` là một hàm hoặc biểu thức (*expression*) trả về một loại [iterator][iterator] đặc biệt gọi là [generator iterator][generator-iterator].
`Generator-iterators` có tính [đánh giá lười][lazy iterator]: chúng không lưu trữ `values` trong bộ nhớ mà chỉ _sinh ra_ các giá trị khi cần đến.

Một hàm generator trông giống như mọi hàm khác, nhưng chứa một hoặc nhiều [biểu thức yield][yield expression].
Mỗi câu lệnh (*statement*) `yield` sẽ tạm dừng việc thực thi mã và lưu lại trạng thái thực thi hiện tại (_bao gồm toàn bộ các biến cục bộ và các khối try_).
Khi generator tiếp tục chạy, nó khôi phục lại trạng thái tại điểm tạm dừng — khác với các hàm thông thường vốn bị đặt lại sau mỗi lần gọi.


<a id="constructing-a-generator"></a>
## Khởi tạo generator

Generator được xây dựng khá giống với các hàm lặp hoặc đệ quy thông thường, nhưng bắt buộc phải có một [biểu thức `yield`](#the-yield-expression), phần này chúng ta sẽ tìm hiểu sâu hơn ở ngay bên dưới.

Một ví dụ là hàm trả về _bình phương_ của các số trong một list cho trước.
Với cách viết hiện tại, toàn bộ dữ liệu đầu vào phải được xử lý xong thì các giá trị mới được trả về:

```python
>>> def squares(list_of_numbers):
...     squares = []
...     for number in list_of_numbers:
...         squares.append(number ** 2)
...     return squares
```

Bạn có thể chuyển đổi hàm đó thành một generator như sau:

```python
>>> def squares_generator(list_of_numbers):
...     for number in list_of_numbers:
...         yield number ** 2
```

Lý do đằng sau cách làm này là bạn nên dùng generator khi không cần tất cả các giá trị _cùng một lúc_.

Điều này giúp tiết kiệm bộ nhớ và năng lực xử lý, vì chỉ giá trị bạn _đang thao tác ở thời điểm hiện tại_ mới được tính toán.


<a id="using-a-generator"></a>
## Sử dụng generator

Generator (_về mặt kỹ thuật là [`generator-iterator`s][generator-iterator] — xem ghi chú bên dưới._) là một loại `iterator` và có thể được dùng ở bất cứ nơi nào trong Python yêu cầu một `iterator` hoặc đối tượng khả lặp (*iterable*) (`iterable`).
Điều này bao gồm các _hàm_ hoặc _đối tượng_ nhận vào một `iterable`/`iterator` làm đối số (*argument*).
Để tìm hiểu sâu hơn, hãy xem [How to Make an Iterator in Python][how-to-iterator].


~~~~exercism/note

Generator-iterator là một tập con đặc biệt của [iterator][iterator].
`Iterators` là cơ chế/giao thức cho phép lặp qua các đối tượng _khả lặp_.
Generator-iterator và iterator do các [`iterables`][iterables] phổ biến trong Python trả về hoạt động rất giống nhau, nhưng có một số điểm khác biệt quan trọng cần lưu ý:

- Chúng được _[đánh giá lười][lazy evaluation]_; phép lặp là _một chiều_ và không thể "lùi lại" giá trị trước đó.
- Chúng bị _tiêu thụ hết_ khi bạn lặp qua các giá trị trả về; không thể đặt lại hay lưu vào bộ nhớ.
- Chúng không thể sắp xếp và không thể đảo ngược.
- Chúng không phải kiểu chuỗi tuần tự và _không_ có `indexes`.
  Bạn không thể tham chiếu tới giá trị trước hoặc sau bằng phép cộng hay phép trừ, cũng không thể dùng cú pháp ngoặc vuông (`[]`) hoặc slicing.
- Chúng không thể dùng với hàm `len()`, vì chúng không có độ dài.
- Chúng có thể _hữu hạn_ hoặc _vô hạn_ — hãy cẩn thận khi thu thập tất cả các giá trị từ một `generator-iterator` _vô hạn_!

[iterator]: https://docs.python.org/3.11/glossary.html#term-iterator
[iterables]: https://wiki.python.org/moin/Iterator
[lazy evaluation]: https://en.wikipedia.org/wiki/Lazy_evaluation
~~~~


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

Các giá trị bên trong một generator cũng có thể được tạo/truy cập thông qua hàm `next()`.
`next()` gọi method `__next__()` của đối tượng generator để "tiến tới" hoặc đánh giá mã nguồn của generator cho đến biểu thức `yield`, rồi "nhường" hay trả về giá trị đó.

```python
>>> squared_numbers = squares_generator([1, 2])

>>> next(squared_numbers)
1
>>> next(squared_numbers)
4
```

Khi một `generator` đã bị tiêu thụ hết và không còn giá trị nào để trả về, nó sẽ ném ra lỗi `StopIteration`.

```python
>>> next(squared_numbers)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
StopIteration
```

<a id="difference-between-iterables-and-generators"></a>
### Sự khác biệt giữa iterable và generator

Generator là một tập con đặc biệt của _iterator_.
`Iterators` là cơ chế/giao thức cho phép lặp qua các đối tượng _khả lặp_.
Generator và các iterator do những [`iterables`][iterables] phổ biến trong Python trả về hoạt động rất giống nhau, nhưng có một số điểm khác biệt quan trọng cần lưu ý:

- Generator chỉ đi _một chiều_; không thể "lùi lại" giá trị trước đó.

- Việc lặp qua generator sẽ tiêu thụ hết các giá trị trả về; không thể đặt lại.

- Generator (_do được đánh giá lười_) không thể sắp xếp và không thể đảo ngược.

- Generator _không_ có `indexes`, nên bạn không thể tham chiếu tới giá trị trước hoặc sau bằng phép cộng hay phép trừ.

- Generator không thể dùng với hàm `len()`.

- Generator có thể _hữu hạn_ hoặc _vô hạn_, vì vậy hãy cẩn thận khi thu thập tất cả các giá trị từ một generator _vô hạn_.

<a id="the-yield-expression"></a>
## Biểu thức yield

[Biểu thức yield][yield expression] rất giống với biểu thức `return`.

_Khác với_ biểu thức `return`, `yield` trả giá trị về cho nơi gọi tại một _thời điểm cụ thể_, đồng thời tạm dừng việc đánh giá/trả về bất kỳ giá trị nào khác cho đến khi có yêu cầu.

Khi `yield` được đánh giá, nó tạm dừng quá trình thực thi của hàm bao ngoài và trả về các giá trị của hàm _tại thời điểm đó_.

Hàm vẫn _giữ nguyên trong scope_, và khi `__next__()` được gọi, quá trình thực thi sẽ tiếp tục cho đến khi gặp `yield` lần nữa.

~~~~exercism/note
Không được phép sử dụng biểu thức `yield` bên ngoài hàm.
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

<a id="why-generators"></a>
## Tại sao nên dùng generator?

Generator rất hữu ích trong nhiều ứng dụng.

Khi làm việc với một tập dữ liệu lớn, bạn có thể không muốn đưa toàn bộ giá trị của nó vào `memory`.
Bạn có thể dùng generator để xử lý dữ liệu lớn theo từng phần nhỏ, giúp tiết kiệm bộ nhớ và cải thiện hiệu năng.

Generator cũng đặc biệt hữu ích khi một quy trình hoặc phép tính trở nên _phức tạp_, _tốn kém_ hoặc _vô hạn_:

```python
>>> def infinite_sequence():
...     current_number = 0
...     while True:
...         yield current_number
...         current_number += 1
```

Giờ đây, mỗi khi `__next__()` được gọi trên đối tượng `infinite_sequence`, nó sẽ trả về _số trước đó_ + 1.


[generator-iterator]: https://docs.python.org/3/glossary.html#term-generator-iterator
[how-to-iterator]: https://treyhunner.com/2018/06/how-to-make-an-iterator-in-python/#Generators:_the_easy_way_to_make_an_iterator
[iterables]: https://wiki.python.org/moin/Iterator
[iterator]: https://docs.python.org/3.11/glossary.html#term-iterator
[lazy iterator]: https://en.wikipedia.org/wiki/Lazy_evaluation
[yield expression]: https://docs.python.org/3.11/reference/expressions.html#yield-expressions
