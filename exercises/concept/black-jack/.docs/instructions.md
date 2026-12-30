# Hướng dẫn

Trong bài tập này, bạn sẽ triển khai một số luật chơi của [Blackjack][blackjack],
chẳng hạn như cách chơi và cách tính điểm.

**Lưu ý** : Trong bài tập này, _`A`_ là lá Át (ace), _`J`_ là lá Bồi (jack), _`Q`_ là lá Đầm (queen), và _`K`_ là lá Già (king).
Các lá Joker được bỏ qua.
Ta giả định dùng [bộ bài Tây chuẩn 52 lá kiểu Pháp][standard_deck], nhưng trong hầu hết phiên bản, nhiều bộ bài được xào lẫn vào nhau để chơi.

## 1. Tính giá trị của một lá bài

Trong Blackjack, từng người chơi tự quyết định lá Át có giá trị 1 hay 11 điểm (_sẽ nói rõ hơn ở phần sau_).
Các lá bài hình (`J`, `Q`, `K`) được tính 10 điểm và mọi lá bài khác có giá trị theo số nút (_giá trị số_) của nó.

Hãy định nghĩa hàm `value_of_card(<card>)` với tham số (*parameter*) `card`.
Hàm này cần trả về _giá trị số_ của chuỗi lá bài được truyền vào.
Vì lá Át có thể nhận nhiều giá trị (1 **hoặc** 11), hàm này tạm thời cố định giá trị của lá Át là 1.
Về sau, bạn sẽ triển khai một hàm khác để xác định giá trị lá Át dựa trên các lá bài hiện có trên tay.

```python
>>> value_of_card('K')
10

>>> value_of_card('4')
4

>>> value_of_card('A')
1
```

## 2. Xác định lá bài có giá trị cao hơn

Hãy định nghĩa hàm `higher_card(<card_one>, <card_two>)` với các tham số `card_one` và `card_two`.
Để tính điểm, giá trị của `J`, `Q` hoặc `K` là 10.
Hàm này cần trả về lá bài có giá trị cao hơn.
Nếu cả hai lá có giá trị bằng nhau, hãy trả về cả hai.
Bạn có thể trả về cả hai lá bằng cách dùng dấu phẩy trong câu lệnh (*statement*) `return`:

```python
# Using a comma in a return creates a Tuple.  Tuples will be covered in a later exercise.
>>> def returning_two_values(value_one, value_two):
        return value_one, value_two

>>> returning_two_values('K', '3')
('K', '3')
```

Vì lá Át có thể mang nhiều giá trị, ta sẽ cố định lá `A` có giá trị là 1 cho nhiệm vụ này.

```python
>>> higher_card('K', '10')
('K', '10')

>>> higher_card('4', '6')
'6'

>>> higher_card('K', 'A')
'K'
```

## 3. Tính giá trị của lá Át

Như đã nhắc ở trên, lá Át có thể mang giá trị 1 **hoặc** 11 điểm.
Người chơi cố gắng đạt tổng điểm càng gần 21 càng tốt, nhưng không được _vượt quá_ 21 (_bị "quắc" / "bust"_).

Hãy định nghĩa hàm `value_of_ace(<card_one>, <card_two>)` với tham số `card_one` và `card_two`, là hai lá bài đã có trên tay _trước khi_ rút thêm một lá Át.
Hàm của bạn cần quyết định xem lá Át sắp tới nên mang giá trị 1 hay 11, rồi trả về giá trị đó.
Hãy nhớ: giá trị của bộ bài kèm lá Át phải càng cao càng tốt _nhưng không_ vượt quá 21.

**Gợi ý**: nếu trên tay đã có sẵn một lá Át, thì giá trị của lá Át sắp tới sẽ là 1.

```python
>>> value_of_ace('6', 'K')
1

>>> value_of_ace('7', '3')
11
```

## 4. Xác định bài "Natural" hoặc "Blackjack"

Nếu người chơi được chia một lá Át (`A`) và một lá 10 điểm (10, `K`, `Q`, hoặc `J`) trong hai lá đầu tiên, người đó đạt 21 điểm.
Đây gọi là bài **blackjack**.


Hãy định nghĩa hàm `is_blackjack(<card_one>, <card_two>)` với tham số `card_one` và `card_two`, là một cặp lá bài.
Xác định xem hai lá bài này có tạo thành **blackjack** hay không, và trả về giá trị boolean `True` nếu có, ngược lại trả về `False`.

**Lưu ý** : Có nhiều cách để _tính_ điểm.
Tuy nhiên nếu có thể, chúng tôi muốn bạn kiểm tra xem có một lá Át và một lá 10 điểm **_trong_** tay bài (_hoặc ở một vị trí nhất định_) hay không, thay vì _cộng tổng_ giá trị các lá bài.

```python
>>> is_blackjack('A', 'K')
True

>>> is_blackjack('10', '9')
False
```

## 5. Tách đôi

Nếu hai lá bài đầu tiên trên tay có cùng giá trị (_ví dụ: hai lá sáu, hoặc một lá `Q` và một lá `K`_), người chơi có thể chọn tách chúng thành hai tay bài riêng biệt.
Thao tác này gọi là "tách đôi" ("splitting pairs").

Hãy định nghĩa hàm `can_split_pairs(<card_one>, <card_two>)` với tham số `card_one` và `card_two`, là một cặp lá bài.
Xác định xem hai lá bài này có thể tách thành hai tay bài không.
Nếu tách được, trả về giá trị boolean `True`, ngược lại trả về `False`.

```python
>>> can_split_pairs('Q', 'K')
True

>>> can_split_pairs('10', 'A')
False
```

## 6. Cược gấp đôi

Khi hai lá bài đầu tiên được chia có tổng bằng 9, 10 hoặc 11 điểm, người chơi có thể đặt thêm một khoản cược bằng đúng mức cược ban đầu.
Thao tác này gọi là "cược gấp đôi" ("doubling down").

Hãy định nghĩa hàm `can_double_down(<card_one>, <card_two>)` với tham số `card_one` và `card_two`, là một cặp lá bài.
Xác định xem hai lá bài này có thể "cược gấp đôi" hay không, và trả về giá trị boolean `True` nếu có, ngược lại trả về `False`.

```python
>>> can_double_down('A', '9')
True

>>> can_double_down('10', '2')
False
```

[blackjack]: https://bicyclecards.com/how-to-play/blackjack/
[standard_deck]: https://en.wikipedia.org/wiki/Standard_52-card_deck
