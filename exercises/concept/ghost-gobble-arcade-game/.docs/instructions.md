# Hướng dẫn

Trong bài tập này, bạn cần triển khai một số luật chơi từ [Pac-Man][Pac-Man], trò chơi arcade kinh điển của thập niên 1980.

Bạn có bốn luật cần triển khai, tất cả đều liên quan đến trạng thái trò chơi.

> _Đừng lo lắng về cách các đối số (*argument*) được tính toán, chỉ cần tập trung vào việc kết hợp các đối số để trả về kết quả mong muốn._

## 1. Xác định xem Pac-Man có ăn một con ma hay không

Định nghĩa hàm `eat_ghost()` nhận hai tham số (*parameter*) (_nếu Pac-Man đang có viên năng lượng hoạt động_ và _nếu Pac-Man đang chạm vào một con ma_) và trả về một giá trị Boolean cho biết Pac-Man có thể ăn con ma hay không.
Hàm này chỉ nên trả về `True` nếu Pac-Man đang có viên năng lượng hoạt động và đang chạm vào một con ma.

```python
>>> eat_ghost(False, True)
...
False
```

## 2. Xác định xem Pac-Man có ghi điểm hay không

Định nghĩa hàm `score()` nhận hai tham số (_nếu Pac-Man đang chạm vào viên năng lượng_ và _nếu Pac-Man đang chạm vào một chấm_) và trả về một giá trị Boolean cho biết Pac-Man có ghi điểm hay không.
Hàm này nên trả về `True` nếu Pac-Man đang chạm vào viên năng lượng hoặc một chấm.

```python
>>> score(True, True)
...
True
```

## 3. Xác định xem Pac-Man có thua hay không

Định nghĩa hàm `lose()` nhận hai tham số (_nếu Pac-Man đang có viên năng lượng hoạt động_ và _nếu Pac-Man đang chạm vào một con ma_) và trả về một giá trị Boolean cho biết Pac-Man có thua hay không.
Hàm này nên trả về `True` nếu Pac-Man đang chạm vào một con ma và không có viên năng lượng hoạt động.

```python
>>> lose(False, True)
...
True
```

## 4. Xác định xem Pac-Man có thắng hay không

Định nghĩa hàm `win()` nhận ba tham số (_nếu Pac-Man đã ăn hết tất cả các chấm_, _nếu Pac-Man đang có viên năng lượng hoạt động_, và _nếu Pac-Man đang chạm vào một con ma_) và trả về một giá trị Boolean cho biết Pac-Man có thắng hay không.
Hàm này nên trả về `True` nếu Pac-Man đã ăn hết tất cả các chấm và chưa thua dựa trên các luật được định nghĩa ở phần 3.

```python
>>> win(False, True, False)
...
False
```

[Pac-Man]: https://en.wikipedia.org/wiki/Pac-Man
