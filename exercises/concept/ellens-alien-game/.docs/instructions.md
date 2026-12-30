# Hướng dẫn

Ellen đang làm một trò chơi trong đó người chơi phải chiến đấu với người ngoài hành tinh.
Cô ấy vừa học về Lập trình hướng đối tượng (OOP) và rất hào hứng muốn tận dụng những gì việc dùng `classes` có thể mang lại cho chương trình của mình.

Thật vui cho Ellen là bạn đã đề nghị giúp đỡ và cô ấy giao cho bạn nhiệm vụ lập trình các người ngoài hành tinh mà người chơi phải chiến đấu.


## 1. Tạo lớp Alien

Định nghĩa lớp Alien với hàm khởi tạo nhận hai tham số (*parameter*) `<x_coordinate>` và `<y_coordinate>`, rồi gán chúng vào hai biến thể hiện `x_coordinate` và `y_coordinate`.
Mỗi người ngoài hành tinh cũng bắt đầu với mức máu là 3, vì vậy biến `health` cũng cần được khởi tạo.

```python
>>> alien = Alien(2, 0)
>>> alien.x_coordinate
2
>>> alien.y_coordinate
0
>>> alien.health
3
```

Giờ đây, mỗi người ngoài hành tinh có thể tự theo dõi vị trí và lượng máu bên trong của riêng nó.

## 2. Phương thức `hit`

Ellen muốn `class` Alien có một `method` `hit` giúp giảm lượng máu của đối tượng (*object*) người ngoài hành tinh đi 1 mỗi khi được gọi.
Nhờ vậy, cô ấy chỉ cần gọi `<alien>.hit()` thay vì phải tự tay thay đổi lượng máu của người ngoài hành tinh.
Việc `hit()` đưa điểm máu _về_ hay _xuống dưới_ 0 là tuỳ bạn quyết định.

```python
>>> alien = Alien(0, 0)

# Initialized health value.
>>> alien.health
3

# Decrements health by 1 point.
>>> alien.hit()
>>> alien.health
2
```

## 3. Phương thức `is_alive`

Bạn nhận ra rằng nếu lượng máu cứ giảm mãi, đến một lúc nào đó nó có thể sẽ chạm 0 (_hoặc thậm chí thấp hơn!_).
Sẽ là một ý hay nếu thêm một `method` `is_alive` để Ellen có thể nhanh chóng gọi kiểm tra xem người ngoài hành tinh còn... à thì... sống hay không. 😉
`<alien>.is_alive()` cần trả về một giá trị boolean.

```python
>>> alien.health
1
>>> alien.is_alive()
True
>>> alien.hit()
>>> alien.health
0
>>> alien.is_alive()
False
```

## 4. Phương thức `teleport`

Trong trò chơi của Ellen, người ngoài hành tinh có khả năng dịch chuyển tức thời!
Bạn cần viết một `method` `teleport` nhận các giá trị `x_coordinate` và `y_coordinate` mới, rồi thay đổi toạ độ của người ngoài hành tinh cho tương ứng.

```python
>>> alien.teleport(5, -4)
>>> alien.x_coordinate
5
>>> alien.y_coordinate
-4
```

## 5. Phương thức `collision_detection`

Rõ ràng là nếu người ngoài hành tinh có thể bị thứ gì đó đánh trúng thì chúng cần phát hiện được khi nào va chạm xảy ra.
Tuy nhiên, các thuật toán phát hiện va chạm có thể khá phức tạp, và bạn chưa biết cách triển khai.
Ellen nói rằng cô ấy sẽ làm phần đó sau, nhưng vẫn muốn có `method` `collision_detection` xuất hiện trong `class` để nhắc nhớ việc xây dựng chức năng này.
Nó sẽ cần nhận một biến nào đó (có thể là một đối tượng khác), nhưng đó thực sự là tất cả những gì bạn biết.
Bạn cần đảm bảo rằng việc đưa định nghĩa `method` này vào `class` không gây ra bất kỳ lỗi nào khi được gọi:

```python
>>> alien.collision_detection(other_object)
>>>
```

## 6. Bộ đếm Alien

Ellen quay lại với một yêu cầu mới dành cho bạn.
Cô ấy muốn theo dõi xem đã có bao nhiêu người ngoài hành tinh được tạo ra trong suốt vòng đời của trò chơi.
Cô ấy nói rằng điều này liên quan đến hệ thống tính điểm.

Ví dụ:

```python
>>> alien_one = Alien(5, 1)
>>> alien_one.total_aliens_created
1
>>> alien_two = Alien(3, 0)
>>> alien_two.total_aliens_created
2
>>> alien_one.total_aliens_created
2
# Accessing the variable from the class directly
>>> Alien.total_aliens_created
2
```

## 7. Tạo một danh sách Alien

Ellen rất thích những gì bạn đã làm cho đến lúc này, nhưng cô ấy còn một nhờ vả nữa.
Cô ấy muốn có một hàm độc lập (_nằm ngoài `class` `Alien()`_) dùng để tạo một `list` các đối tượng `Alien()` từ một danh sách các vị trí (dưới dạng `tuples`).

Ví dụ:

```python
>>> alien_start_positions = [(4, 7), (-1, 0)]
>>> aliens = new_aliens_collection(alien_start_positions)
...
>>> for alien in aliens:
...     print(alien.x_coordinate, alien.y_coordinate)
(4, 7)
(-1, 0)
```
