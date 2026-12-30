# Hướng dẫn

Chaitana sở hữu một công viên giải trí rất nổi tiếng.
Cô chỉ có duy nhất một trò chơi nằm ngay trung tâm khu vườn được chăm chút tuyệt đẹp: Tàu lượn siêu tốc lớn nhất thế giới (The Biggest Roller Coaster in the World(TM)).
Dù chỉ có một điểm tham quan duy nhất này, mọi người từ khắp nơi trên thế giới vẫn kéo đến và xếp hàng hàng giờ để có cơ hội trải nghiệm tàu lượn siêu tốc của Chaitana.

Có hai hàng đợi cho trò chơi này, mỗi hàng đợi được biểu diễn dưới dạng một `list`:

1. Hàng đợi thường (Normal Queue)
2. Hàng đợi nhanh (Express Queue, _còn gọi là Fast-track_) - nơi mọi người trả thêm tiền để được ưu tiên vào trước.


Bạn được nhờ viết một số đoạn code để quản lý khách tại công viên tốt hơn.
Bạn cần cài đặt các hàm sau càng sớm càng tốt trước khi khách (và sếp của bạn, Chaitana!) trở nên cáu kỉnh.
Hãy đọc kỹ yêu cầu.
Một số tác vụ yêu cầu bạn thay đổi hoặc cập nhật hàng đợi hiện tại, trong khi một số khác yêu cầu bạn tạo một bản sao của nó.


## 1. Thêm tôi vào hàng đợi

Định nghĩa hàm `add_me_to_the_queue()` nhận 4 tham số (*parameter*) `<express_queue>, <normal_queue>, <ticket_type>, <person_name>` và trả về hàng đợi phù hợp đã được cập nhật với tên của người đó.


1. `<ticket_type>` là một `int` với `1 == express_queue` và `0 == normal_queue`.
2. `<person_name>` là tên (kiểu `str`) của người cần thêm vào hàng đợi tương ứng.


```python
>>> add_me_to_the_queue(express_queue=["Tony", "Bruce"], normal_queue=["RobotGuy", "WW"], ticket_type=1, person_name="RichieRich")
...
["Tony", "Bruce", "RichieRich"]

>>> add_me_to_the_queue(express_queue=["Tony", "Bruce"], normal_queue=["RobotGuy", "WW"], ticket_type=0, person_name="HawkEye")
....
["RobotGuy", "WW", "HawkEye"]
```

## 2. Bạn bè tôi đang ở đâu?

Một người đến công viên muộn nhưng muốn nhập vào hàng đợi nơi bạn bè của họ đang chờ.
Nhưng họ không biết bạn bè đang đứng ở đâu và cũng không có sóng điện thoại để gọi.

Định nghĩa hàm `find_my_friend()` nhận 2 tham số `queue` và `friend_name` và trả về vị trí trong hàng đợi của tên người bạn đó.


1. `<queue>` là `list` những người đang đứng trong hàng đợi.
2. `<friend_name>` là tên người bạn mà bạn cần tìm chỉ số (vị trí trong hàng đợi).

Lưu ý: chỉ số bắt đầu từ 0 từ bên trái, và -1 từ bên phải.


```python
>>> find_my_friend(queue=["Natasha", "Steve", "T'challa", "Wanda", "Rocket"], friend_name="Steve")
...
1
```


## 3. Tôi có thể vào đứng cùng họ không?

Khi đã tìm thấy bạn bè của họ (ở tác vụ #2 bên trên), người đến muộn muốn vào đứng cùng họ tại vị trí của họ trong hàng đợi.
Định nghĩa hàm `add_me_with_my_friends()` nhận 3 tham số `queue`, `index`, và `person_name`.


1. `<queue>` là `list` những người đang đứng trong hàng đợi.
2. `<index>` là vị trí cần thêm người mới vào.
3. `<person_name>` là tên của người cần thêm tại vị trí chỉ số đó.

Trả về hàng đợi đã được cập nhật với tên người đến muộn.


```python
>>> add_me_with_my_friends(queue=["Natasha", "Steve", "T'challa", "Wanda", "Rocket"], index=1, person_name="Bucky")
...
["Natasha", "Bucky", "Steve", "T'challa", "Wanda", "Rocket"]
```

## 4. Kẻ xấu tính trong hàng đợi

Bạn vừa nghe từ hàng đợi rằng có một kẻ rất xấu tính đang xô đẩy, la hét và gây rối.
Bạn cần đuổi kẻ quấy rối đó ra ngoài vì hành vi xấu!


Định nghĩa hàm `remove_the_mean_person()` nhận 2 tham số `queue` và `person_name`.


1. `<queue>` là `list` những người đang đứng trong hàng đợi.
2. `<person_name>` là tên người cần đuổi ra ngoài.

Trả về hàng đợi đã được cập nhật không còn tên kẻ xấu tính.

```python
>>> remove_the_mean_person(queue=["Natasha", "Steve", "Eltran", "Wanda", "Rocket"], person_name="Eltran")
...
["Natasha", "Steve", "Wanda", "Rocket"]
```


## 5. Người trùng tên

Có thể bạn chưa thấy hai người không quen biết nhau mà trông giống hệt nhau, nhưng bạn _chắc chắn_ đã thấy những người không quen biết có cùng tên y hệt (_namefellows_)!
Hôm nay, có vẻ như có rất nhiều người trùng tên có mặt ở công viên.
Bạn muốn biết một cái tên cụ thể xuất hiện bao nhiêu lần trong hàng đợi.

Định nghĩa hàm `how_many_namefellows()` nhận 2 tham số `queue` và `person_name`.

1. `<queue>` là `list` những người đang đứng trong hàng đợi.
2. `<person_name>` là cái tên mà bạn nghĩ có thể xuất hiện nhiều hơn một lần trong hàng đợi.


Trả về số lần xuất hiện của `person_name`, dưới dạng `int`.


```python
>>> how_many_namefellows(queue=["Natasha", "Steve", "Eltran", "Natasha", "Rocket"], person_name="Natasha")
...
2
```

## 6. Loại bỏ người cuối cùng

Đáng tiếc là hôm nay công viên quá đông và bạn cần mời người cuối cùng trong hàng đợi thường rời đi (_bạn sẽ tặng họ một phiếu giảm giá để quay lại đi hàng đợi nhanh vào ngày khác_).
Bạn cần định nghĩa hàm `remove_the_last_person()` nhận 1 tham số `queue`, là danh sách những người đang đứng trong hàng đợi.

Bạn nên cập nhật `list` và đồng thời `return` tên người đã bị loại bỏ, để bạn có thể viết phiếu cho họ.


```python
>>> remove_the_last_person(queue=["Natasha", "Steve", "Eltran", "Natasha", "Rocket"])
...
'Rocket'
```

## 7. Sắp xếp danh sách hàng đợi

Vì mục đích quản trị, bạn cần lấy tất cả tên trong một hàng đợi theo thứ tự bảng chữ cái.


Định nghĩa hàm `sorted_names()` nhận 1 đối số (*argument*) là `queue` (`list` những người đang đứng trong hàng đợi), và trả về một bản sao đã được sắp xếp bằng `sorted` của `list` đó.


```python
>>> sorted_names(queue=["Natasha", "Steve", "Eltran", "Natasha", "Rocket"])
...
['Eltran', 'Natasha', 'Natasha', 'Rocket', 'Steve']
```
