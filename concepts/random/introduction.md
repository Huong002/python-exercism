# Giới thiệu

Nhiều chương trình cần các giá trị ngẫu nhiên (_có vẻ như_) để mô phỏng các sự kiện trong thế giới thực.

Các ví dụ phổ biến, quen thuộc gồm có:
- Tung đồng xu: một giá trị ngẫu nhiên từ `('Heads', 'Tails')`.
- Gieo xúc xắc: một số nguyên ngẫu nhiên từ 1 đến 6.
- Xào bài: sắp xếp ngẫu nhiên một danh sách các lá bài.
- Tạo cây cối và bụi rậm trong mô phỏng đồ hoạ 3-D.

Việc tạo ra các giá trị _thực sự_ ngẫu nhiên bằng máy tính là một [thách thức kỹ thuật khó đáng ngạc nhiên][truly-random], nên bạn có thể thấy những kết quả này được gọi là "giả ngẫu nhiên" (*pseudorandom*).

Trong thực tế, một thư viện được thiết kế tốt như module [`random`][random] trong thư viện chuẩn (*standard library*) của Python rất nhanh, linh hoạt và cho kết quả đủ tốt cho hầu hết các ứng dụng mô hình hoá, mô phỏng và trò chơi.

Trong phần giới thiệu ngắn này, chúng ta sẽ xem bốn hàm được dùng phổ biến nhất trong module.
Chúng tôi khuyến khích bạn khám phá đầy đủ tài liệu về [`random`][random], vì ở đó còn rất nhiều công cụ và tuỳ chọn khác.


~~~~exercism/caution

**KHÔNG** được dùng module `random` cho các ứng dụng bảo mật hoặc mật mã học!

Thay vào đó, Python cung cấp module [`secrets`][secrets].
Module này được tối ưu riêng cho bảo mật mật mã học.
Bạn có thể xem một số vấn đề trước đây và lý do tạo ra module secrets trong [PEP 506][PEP 506].

[secrets]: https://docs.python.org/3.11/library/secrets.html#module-secrets
[PEP 506]: https://peps.python.org/pep-0506/
~~~~


Trước khi có thể dùng các công cụ trong module `random`, bạn phải import nó trước:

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

Để tránh phải gõ lại tên module, bạn có thể import trực tiếp các hàm cụ thể theo tên:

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



## `randrange()` và `randint()`

Như trong ví dụ đầu tiên ở trên, hàm `randrange()` có ba dạng:

1. `randrange(stop)` trả về một số nguyên `n` sao cho `0 <= n < stop`
2. `randrange(start, stop)` trả về một số nguyên `n` sao cho `start <= n < stop`
3. `randrange(start, stop, step)` trả về một số nguyên `n` sao cho `start <= n < stop`
    và `n` nằm trong dãy `start, start + step, start + 2*step...`

Với trường hợp phổ biến nhất khi `step == 1`, `randint(a, b)` có thể tiện lợi và dễ đọc hơn.
Các kết quả có thể có từ `randint()` _bao gồm cả_ cận trên, nên `randint(a, b)` tương đương với `randrange(a, b+1)`.



## `choice()` và `choices()`

Hai hàm này giả định bạn bắt đầu từ một [sequence][sequence-types] hoặc một container nào đó.
Thông thường đó sẽ là một `list`, hoặc với một số hạn chế nhất định là một `tuple` hay `set` (_`tuple` là bất biến (*immutable*), còn `set` không có thứ tự_).

Hàm `choice()` sẽ trả về một phần tử được chọn ngẫu nhiên từ một dãy cho trước, còn `choices()` sẽ trả về một số lượng phần tử xác định (`k`) được chọn ngẫu nhiên từ một dãy cho trước.
Trong các ví dụ trên, chúng ta giả định một đồng xu cân bằng với xác suất ngửa và sấp như nhau, nhưng bạn cũng có thể chỉ định trọng số.

Ví dụ, nếu một túi có 10 quả bóng đỏ và 15 quả bóng xanh lá, và chúng ta muốn rút ngẫu nhiên một quả:


```python
>>> random.choices(['red', 'green'], [10, 15])
['red']
```

[random]: https://docs.python.org/3/library/random.html
[sequence-types]: https://docs.python.org/3/library/stdtypes.html#sequence-types-list-tuple-range
[truly-random]: https://www.malwarebytes.com/blog/news/2013/09/in-computers-are-random-numbers-really-random
