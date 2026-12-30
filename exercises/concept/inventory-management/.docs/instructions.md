# Hướng dẫn

Trong bài tập này, bạn sẽ quản lý một hệ thống kho hàng.

Kho hàng cần được sắp xếp theo tên vật phẩm và phải theo dõi số lượng vật phẩm hiện có.

Bạn sẽ phải xử lý việc thêm vật phẩm vào kho hàng.
Mỗi khi một vật phẩm xuất hiện trong danh sách đầu vào, số lượng của vật phẩm đó cần được tăng thêm `1` trong kho hàng.
Bạn cũng sẽ phải xử lý việc xoá vật phẩm khỏi kho hàng bằng cách giảm số lượng đi `1` khi được yêu cầu.

Cuối cùng, bạn cần triển khai một hàm trả về tất cả các cặp khoá-giá trị trong kho hàng dưới dạng một `list` các `tuples`.


## 1. Tạo kho hàng từ một danh sách

Triển khai hàm `create_inventory(<input list>)` để tạo một "kho hàng" từ danh sách vật phẩm đầu vào.
Hàm này cần trả về một `dict` chứa tên từng vật phẩm đi kèm với số lượng tương ứng.

```python
>>> create_inventory(["coal", "wood", "wood", "diamond", "diamond", "diamond"])
{"coal":1, "wood":2, "diamond":3}
```

## 2. Thêm vật phẩm từ danh sách vào một dictionary đã có

Triển khai hàm `add_items(<inventory dict>, <item list>)` để thêm một danh sách vật phẩm vào kho hàng được truyền vào:

```python
>>> add_items({"coal":1}, ["wood", "iron", "coal", "wood"])
{"coal":2, "wood":2, "iron":1}
```

## 3. Giảm số lượng vật phẩm trong kho hàng

Triển khai hàm `decrement_items(<inventory dict>, <items list>)` nhận một `list` các vật phẩm.
Hàm của bạn cần trừ `1` khỏi số lượng của vật phẩm mỗi lần vật phẩm đó xuất hiện trong `list`:

```python
>>> decrement_items({"coal":3, "diamond":1, "iron":5}, ["diamond", "coal", "iron", "iron"])
{"coal":2, "diamond":0, "iron":3}
```

Số lượng vật phẩm trong kho hàng không được phép giảm xuống dưới 0.
Nếu số lần một vật phẩm xuất hiện trong `list` đầu vào vượt quá số lượng hiện có, số lượng được ghi nhận cho vật phẩm đó phải giữ ở mức 0.
Các yêu cầu giảm số lượng tiếp theo cần bị bỏ qua khi số lượng đã về 0.

```python
>>> decrement_items({"coal":2, "wood":1, "diamond":2}, ["coal", "coal", "wood", "wood", "diamond"])
{"coal":0, "wood":0, "diamond":1}
```

## 4. Xoá hoàn toàn một mục khỏi kho hàng

Triển khai hàm `remove_item(<inventory dict>, <item>)` để xoá hoàn toàn một vật phẩm và số lượng của nó khỏi kho hàng:

```python
>>> remove_item({"coal":2, "wood":1, "diamond":2}, "coal")
{"wood":1, "diamond":2}
```

Nếu không tìm thấy vật phẩm trong kho hàng, hàm cần trả về kho hàng ban đầu mà không thay đổi gì.

```python
>>> remove_item({"coal":2, "wood":1, "diamond":2}, "gold")
{"coal":2, "wood":1, "diamond":2}
```

## 5. Trả về toàn bộ nội dung của kho hàng

Triển khai hàm `list_inventory(<inventory dict>)` nhận một kho hàng và trả về một danh sách các `tuple` `(item, quantity)`.
Danh sách chỉ được bao gồm các vật phẩm _còn sẵn_ (_có số lượng lớn hơn 0_):

```python
>>> list_inventory({"coal":7, "wood":11, "diamond":2, "iron":7, "silver":0})
[('coal', 7), ('diamond', 2), ('iron', 7), ('wood', 11)]
```
