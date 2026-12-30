# Giới thiệu

Nhiều chương trình cần các giá trị (_có vẻ_) ngẫu nhiên để mô phỏng các sự kiện trong đời thực.

Các ví dụ quen thuộc và phổ biến bao gồm:
- Tung đồng xu: một giá trị ngẫu nhiên từ `('Heads', 'Tails')`.
- Đổ xúc xắc: một số nguyên ngẫu nhiên từ 1 đến 6.
- Xào bài: một cách sắp xếp ngẫu nhiên của danh sách lá bài.

Việc tạo ra các giá trị thực sự ngẫu nhiên bằng máy tính là một [thách thức kỹ thuật khó đáng ngạc nhiên][truly-random], vì vậy bạn có thể thấy những kết quả này được gọi là "giả ngẫu nhiên" (*pseudorandom*).

Trong thực tế, một thư viện được thiết kế tốt như module [`random`][random] trong thư viện chuẩn (*standard library*) Python chạy nhanh, linh hoạt và cho kết quả đủ tốt cho hầu hết các ứng dụng mô hình hoá, mô phỏng và trò chơi.

Phần còn lại của trang này sẽ liệt kê một vài hàm phổ biến nhất trong `random`.
Chúng tôi khuyến khích bạn khám phá toàn bộ tài liệu của `random`, vì còn rất nhiều tuỳ chọn hơn những gì được đề cập ở đây.



~~~~exercism/caution

__KHÔNG__ nên sử dụng module `random` cho các ứng dụng bảo mật hoặc mật mã học.

Thay vào đó, Python cung cấp module [`secrets`][secrets].
Module này được tối ưu riêng cho bảo mật mật mã học.
Bạn có thể xem một số vấn đề trước đây và lý do tạo ra module secrets trong [PEP 506][PEP 506].

[secrets]: https://docs.python.org/3.11/library/secrets.html#module-secrets
[PEP 506]: https://peps.python.org/pep-0506/
~~~~



## Import

Trước khi có thể sử dụng các công cụ trong module `random`, trước hết bạn phải import nó:

```python
>>> import random

# Choose random integer from a range
>>> random.randrange(1000)
360

>>> random.randrange(-1, 500)
228

>>> random.randrange(-10, 11, 2)
-8

# Choose random integer between two values (inclusive)
>>> random.randint(5, 25)
22

```

Để tránh phải gõ tên module, bạn có thể import trực tiếp các hàm cụ thể theo tên:

```python
>>> from random import choice, choices

# Using choice() to pick Heads or Tails 10 times
>>> tosses = []
... for side in range(10):
...    tosses.append(choice(['H', 'T']))    

>>> print(tosses)
['H', 'H', 'H', 'H', 'H', 'H', 'H', 'T', 'T', 'H']


# Using choices() to pick Heads or Tails 8 times
>>> picks = []
... picks.extend(choices(['H', 'T'], k=8))
... print(picks)
['T', 'H', 'H', 'T', 'H', 'H', 'T', 'T']
```


## Tạo số nguyên ngẫu nhiên

Hàm `randrange()` có ba dạng để chọn một giá trị ngẫu nhiên từ `range(start, stop, step)`:
  1. `randrange(stop)` trả về một số nguyên `n` sao cho `0 <= n < stop`
  2. `randrange(start, stop)` trả về một số nguyên `n` sao cho `start <= n < stop`
  3. `randrange(start, stop, step)` trả về một số nguyên `n` sao cho `start <= n < stop` và `n` nằm trong dãy `start, start + step, start + 2*step...`

Trong trường hợp phổ biến khi `step == 1`, hàm `randint(a, b)` có thể tiện lợi và dễ đọc hơn.
Các kết quả có thể có của `randint()` _bao gồm cả_ cận trên, nên `randint(a, b)` tương đương với `randrange(a, b+1)`:

```python
>>> import random

# Select one number at random from the range 0, 499
>>> random.randrange(500)
219

# Select 10 numbers at random between 0 and 9 two steps apart.
>>> numbers = []
... for integer in range(10):
...    numbers.append(random.randrange(0, 10, 2))

>>> print(numbers)
[2, 8, 4, 0, 4, 2, 6, 6, 8, 8]

# roll a die
>>> random.randint(1, 6)  
4
```



## Làm việc với dãy phần tử

Các hàm trong phần này giả định rằng bạn đang bắt đầu từ một [dãy phần tử][sequence-types] hoặc một cấu trúc chứa khác.


Đây thường sẽ là một `list`, hoặc với một số hạn chế nhất định, một `tuple` hay một `set` (_`tuple` là kiểu bất biến (*immutable*), còn `set` không có thứ tự_).



### `choice()` và `choices()`

Hàm `choice()` sẽ trả về một phần tử được chọn ngẫu nhiên từ một dãy cho trước.
Ở dạng đơn giản nhất, đó có thể là việc tung đồng xu:

```python
# This will pick one of the two values in the list at random 5 separate times 
>>> [random.choice(['H', 'T']) for _ in range(5)]
['T', 'H', 'H', 'T', 'H']
```


Về cơ bản, chúng ta có thể làm điều tương tự bằng hàm `choices()`, truyền vào đối số (*argument*) từ khoá là độ dài danh sách:

```python
>>> random.choices(['H', 'T'], k=5)
['T', 'H', 'T', 'H', 'H']
```


Trong các ví dụ trên, chúng ta giả định một đồng xu đồng chất với xác suất sấp và ngửa ngang nhau, nhưng bạn cũng có thể chỉ định trọng số.
Ví dụ, nếu một chiếc túi chứa 10 quả bóng đỏ và 15 quả bóng xanh lá, và chúng ta muốn rút ngẫu nhiên một quả:

```python
>>> random.choices(['red', 'green'], [10, 15])
['red']
```



### `sample()`

Ví dụ dùng `choices()` ở trên giả định điều mà các nhà thống kê gọi là ["lấy mẫu có hoàn lại"][sampling-with-replacement].
Mỗi lần chọn **không ảnh hưởng** đến xác suất của các lần chọn tiếp theo, và phân phối của các lựa chọn tiềm năng vẫn giữ nguyên từ lần chọn này sang lần chọn khác.


Trong ví dụ về bóng đỏ và bóng xanh lá: sau mỗi lần chọn, chúng ta _bỏ lại_ quả bóng vào túi và lắc đều trước lần chọn tiếp theo.
Điều này trái ngược với tình huống chúng ta rút ra một quả bóng đỏ và _để nó ở ngoài_.
Việc không bỏ lại quả bóng có nghĩa là số bóng đỏ trong túi giờ ít đi, và lần chọn tiếp theo sẽ _ít có khả năng_ là màu đỏ hơn.

Để mô phỏng kiểu "lấy mẫu không hoàn lại" này, module `random` cung cấp hàm `sample()`.
Cú pháp của `sample()` tương tự `choices()`, ngoại trừ việc nó bổ sung tham số (*parameter*) từ khoá `counts`:


```python
>>> random.sample(['red', 'green'], counts=[10, 15], k=10)
['green', 'green', 'green', 'green', 'green', 'red', 'red', 'red', 'red', 'green']
```

Các mẫu được trả về theo đúng thứ tự chúng được chọn.



### `shuffle()`

Cả `choices()` và `sample()` đều trả về danh sách mới khi `k > 1`.
Ngược lại, `shuffle()` xáo trộn ngẫu nhiên thứ tự của một danh sách _**tại chỗ**_, và thứ tự ban đầu sẽ bị mất:

```python
>>> my_list = [1, 2, 3, 4, 5]
>>> random.shuffle(my_list)
>>> my_list
[4, 1, 5, 2, 3]
```


## Làm việc với các phân phối

Cho đến giờ, chúng ta chỉ tập trung vào các trường hợp mọi kết quả đều có khả năng xảy ra như nhau.
Ví dụ, `random.randrange(100)` có khả năng trả về bất kỳ số nguyên nào từ 0 đến 99 như nhau.

Nhiều tình huống thực tế phức tạp hơn thế rất nhiều.
Do đó, các nhà thống kê đã tạo ra rất nhiều loại [`distributions`][probability-distribution] để mô tả các kết quả "đời thực" bằng toán học.



### Phân phối đều

Với số nguyên, `randrange()` và `randint()` được dùng khi mọi xác suất đều bằng nhau.
Đây gọi là phân phối [`uniform`][uniform-distribution].


Cũng có các hàm số thực dấu phẩy động tương đương với `randrange()` và `randint()`.

__`random()`__ trả về một giá trị `float` là `x` sao cho `0.0 <= x < 1.0`.

__`uniform(a, b)`__ trả về `x` sao cho `a <= x <= b`.

```python
>>> [round(random.random(), 3) for _ in range(5)]
[0.876, 0.084, 0.483, 0.22, 0.863]

>>> [round(random.uniform(2, 5), 3) for _ in range(5)]
[2.798, 2.539, 3.779, 3.363, 4.33]
```



### Phân phối Gauss

Còn gọi là phân phối "chuẩn" (*normal*) hoặc đường cong "hình chuông" (*bell-shaped*), đây là cách rất phổ biến để mô tả sai số trong các giá trị đo được.

Ví dụ, giả sử nhà máy nơi bạn làm việc vừa mua 10.000 con bu-lông đáng lẽ phải giống hệt nhau.
Bạn muốn cài đặt robot trong nhà máy để xử lý chúng, nên bạn cân một mẫu gồm 100 con và thấy khối lượng trung bình (`mean`) của chúng là 4.731g.
Gần như không có khả năng tất cả đều nặng chính xác 4.731g.
Có thể bạn thấy các giá trị dao động từ 4.627 đến 4.794g nhưng tập trung quanh mức 4.731g.

Đây là [`Gaussian distribution`][gaussian-distribution], trong đó xác suất đạt đỉnh tại giá trị trung bình và giảm dần đối xứng về hai phía (do đó có tên "hình chuông").
Để mô phỏng điều này trong phần mềm, chúng ta cần cách chỉ định độ rộng của đường cong (_thường thì bu-lông đắt tiền sẽ tập trung sát giá trị trung bình hơn so với bu-lông rẻ tiền!_).

Theo quy ước, điều này được thực hiện bằng [`standard deviation`][standard-deviation] (độ lệch chuẩn): giá trị nhỏ tạo đường cong nhọn, hẹp; giá trị lớn tạo đường cong thấp, rộng.
Các nhà toán học rất thích chữ cái Hy Lạp, nên chúng ta dùng `μ` ('mu') để biểu diễn giá trị trung bình và `σ` ('sigma') để biểu diễn độ lệch chuẩn.
Vì vậy, nếu bạn đọc thấy "95% giá trị nằm trong khoảng 2σ quanh μ" hay "hạt Higgs đã được phát hiện với độ tin cậy 5-sigma", những nhận xét đó đều liên quan đến độ lệch chuẩn.

```python
>>> mu = 4.731
>>> sigma = 0.316
>>> [round(random.gauss(mu, sigma), 3) for _ in range(5)]
[4.72, 4.957, 4.64, 4.556, 4.968]
```

[gaussian-distribution]: https://simple.wikipedia.org/wiki/Normal_distribution
[probability-distribution]: https://simple.wikipedia.org/wiki/Probability_distribution
[random]: https://docs.python.org/3/library/random.html
[sampling-with-replacement]: https://www.youtube.com/watch?v=LnGFL_A6A6A
[sequence-types]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[standard-deviation]: https://simple.wikipedia.org/wiki/Standard_deviation
[truly-random]: https://www.malwarebytes.com/blog/news/2013/09/in-computers-are-random-numbers-really-random
[uniform-distribution]: https://www.investopedia.com/terms/u/uniform-distribution.asp#:~:text=In%20statistics%2C%20uniform%20distribution%20refers,a%20spade%20is%20equally%20likely.
