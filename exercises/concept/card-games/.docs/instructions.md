# Hướng dẫn

Elyse đang rất mong được chơi poker (và các trò chơi bài khác) trong chuyến đi Vegas sắp tới.
Là một người rất thích "tự theo dõi", cô ấy muốn viết vài hàm nhỏ giúp ghi chép các ván chơi và nhờ bạn hỗ trợ suy nghĩ cách làm.

## 1. Theo dõi các ván Poker

Elyse đặc biệt thích poker và muốn theo dõi xem cô ấy đã chơi bao nhiêu ván - cũng như _đó là những ván nào_.
Mỗi ván đều có số thứ tự riêng và mỗi bàn đều hiển thị số ván đang chơi.
Elyse chọn một bàn và ngồi xuống chơi ván đầu tiên.
Cô ấy dự định chơi ba ván.

Hãy triển khai hàm `get_rounds(<round_number>)` nhận số thứ tự của ván hiện tại và trả về một `list` duy nhất gồm ván đó và _hai ván tiếp theo_:

```python
>>> get_rounds(27)
[27, 28, 29]
```

## 2. Gom tất cả các ván vào cùng một nơi

Elyse chơi vài ván ở bàn đầu tiên, sau đó nghỉ giải lao rồi chơi thêm vài ván nữa ở bàn thứ hai ... nhưng kết quả là mỗi bàn lại có một danh sách riêng!
Cô ấy muốn gộp hai danh sách lại để có thể theo dõi tất cả các ván poker ở cùng một nơi.

Hãy triển khai hàm `concatenate_rounds(<rounds_1>, <rounds_2>)` nhận hai list và trả về một `list` duy nhất gồm tất cả các ván trong `list` đầu tiên, nối tiếp bởi tất cả các ván trong `list` thứ hai:

```python
>>> concatenate_rounds([27, 28, 29], [35, 36])
[27, 28, 29, 35, 36]
```

## 3. Tìm các ván trước đó

Khi nói về một số ván Poker trước đó, một người chơi khác nhận xét hai ván có diễn biến giống nhau đến lạ.
Elyse không chắc mình có chơi những ván đó hay không.

Hãy triển khai hàm `list_contains_round(<rounds>, <round_number>)` nhận hai đối số (*argument*): danh sách các ván đã chơi và số thứ tự của một ván.
Hàm sẽ trả về `True` nếu ván đó có trong danh sách đã chơi, và `False` nếu không:

```python
>>> list_contains_round([27, 28, 29, 35, 36], 29)
True

>>> list_contains_round([27, 28, 29, 35, 36], 30)
False
```

## 4. Tính trung bình giá trị lá bài

Elyse muốn thử một trò chơi mới gọi là Black Joe.
Trò này khá giống Black Jack - nơi mục tiêu là có tổng giá trị các lá bài đạt mức mục tiêu - nhưng trong Black Joe, mục tiêu là làm cho _giá trị trung bình_ của các lá bài bằng 7.
Giá trị trung bình được tính bằng cách cộng tất cả giá trị lá bài rồi chia cho số lượng lá bài trên tay.

Hãy triển khai hàm `card_average(<hand>)` trả về giá trị trung bình của một tay bài Black Joe.

```python
>>> card_average([5, 6, 7])
6.0
```

## 5. Các cách tính trung bình khác

Trong Black Joe, tốc độ rất quan trọng.
Elyse muốn thử tìm cách tính giá trị trung bình nhanh hơn.

Cô ấy nghĩ ra hai cách để lấy một con số _gần giống trung bình_:

- Lấy trung bình của lá bài _đầu tiên_ và _cuối cùng_ trên tay.
- Dùng trung vị (lá bài nằm giữa) của tay bài.
  
Hãy triển khai hàm `approx_average_is_average(<hand>)`, nhận `hand` là một list chứa giá trị các lá bài trên tay bạn.

Trả về `True` nếu _một trong hai_ `or` _cả hai_ chiến lược trên cho ra kết quả _bằng_ với _giá trị trung bình thực sự_.

Lưu ý: _Độ dài của mọi tay bài đều là số lẻ để dễ tìm trung vị._

```python
>>> approx_average_is_average([1, 2, 3])
True

>>> approx_average_is_average([2, 3, 4, 8, 8])
True

>>> approx_average_is_average([1, 2, 3, 5, 9])
False
```

## 6. Thêm các kỹ thuật tính trung bình

Bị cuốn hút bởi kết quả thử nghiệm tính trung bình, Elyse tự hỏi liệu việc lấy trung bình các lá bài ở vị trí _chẵn_ so với trung bình các lá bài ở vị trí _lẻ_ có cho cùng kết quả hay không.
Đến lúc viết thêm một hàm thử nghiệm rồi!

Hãy triển khai hàm `average_even_is_average_odd(<hand>)` trả về một giá trị boolean cho biết trung bình của các lá bài ở chỉ số chẵn có bằng trung bình của các lá bài ở chỉ số lẻ hay không.

```python
>>> average_even_is_average_odd([1, 2, 3])
True

>>> average_even_is_average_odd([1, 2, 3, 4])
False
```

## 7. Luật ván thưởng

Cứ mỗi ván thứ 11 trong Black Joe là một ván thưởng với luật đặc biệt: nếu lá bài cuối cùng bạn rút được là lá Jack, bạn được nhân đôi giá trị của nó.

Hãy triển khai hàm `maybe_double_last(<hand>)` nhận một tay bài và kiểm tra xem lá cuối cùng có phải là Jack (11) hay không.
Nếu lá cuối cùng **đúng là** Jack (11), hãy nhân đôi giá trị của nó trước khi trả về tay bài.

```python
>>> hand = [5, 9, 11]
>>> maybe_double_last(hand)
[5, 9, 22]

>>> hand = [5, 9, 10]
>>> maybe_double_last(hand)
[5, 9, 10]
```
