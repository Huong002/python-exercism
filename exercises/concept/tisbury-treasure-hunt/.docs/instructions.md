# Hướng dẫn

Azara và Rui là hai đồng đội đang tham gia một cuộc săn tìm kho báu theo chủ đề cướp biển.
Một người giữ danh sách các kho báu kèm toạ độ trên bản đồ, người kia giữ danh sách tên các địa điểm kèm toạ độ trên bản đồ.
Họ cũng được phát những tấm bản đồ trống có đánh dấu điểm xuất phát là YOU ARE HERE.

<br>
<table>
<tr><th>Azara's List</th><th></th><th>Rui's List</th></tr>
<tr><td>

| Treasure                    | Coordinates |
| --------------------------- | ----------- |
| Amethyst Octopus            | 1F          |
| Angry Monkey Figurine       | 5B          |
| Antique Glass Fishnet Float | 3D          |
| Brass Spyglass              | 4B          |
| Carved Wooden Elephant      | 8C          |
| Crystal Crab                | 6A          |
| Glass Starfish              | 6D          |
| Model Ship in Large Bottle  | 8A          |
| Pirate Flag                 | 7F          |
| Robot Parrot                | 1C          |
| Scrimshawed Whale Tooth     | 2A          |
| Silver Seahorse             | 4E          |
| Vintage Pirate Hat          | 7E          |

</td><td></td><td>

| Location Name                         | Coordinates | Quadrant  |
| ------------------------------------- | ----------- | --------- |
| Seaside Cottages                      | ("1", "C")  | Blue      |
| Aqua Lagoon (Island of Mystery)       | ("1", "F")  | Yellow    |
| Deserted Docks                        | ("2", "A")  | Blue      |
| Spiky Rocks                           | ("3", "D")  | Yellow    |
| Abandoned Lighthouse                  | ("4", "B")  | Blue      |
| Hidden Spring (Island of Mystery)     | ("4", "E")  | Yellow    |
| Stormy Breakwater                     | ("5", "B")  | Purple    |
| Old Schooner                          | ("6", "A")  | Purple    |
| Tangled Seaweed Patch                 | ("6", "D")  | Orange    |
| Quiet Inlet (Island of Mystery)       | ("7", "E")  | Orange    |
| Windswept Hilltop (Island of Mystery) | ("7", "F")  | Orange    |
| Harbor Managers Office                | ("8", "A")  | Purple    |
| Foggy Seacave                         | ("8", "C")  | Purple    |

</td></tr>
</table>

<br>

Nhưng mọi thứ đang hơi lộn xộn: toạ độ của Azara dường như được định dạng và sắp xếp khác với toạ độ của Rui, và họ cứ phải nhìn qua lại giữa hai danh sách để tìm xem kho báu nào ứng với địa điểm nào.
Là những người mới học Python, họ nhờ bạn giúp viết một chương trình nhỏ (thực ra là một tập hợp các hàm) để tổ chức thông tin cuộc săn kho báu của họ gọn gàng hơn.

## 1. Trích xuất toạ độ

Hãy triển khai hàm `get_coordinate()` nhận một cặp `(treasure, coordinate)` từ danh sách của Azara và chỉ trả về toạ độ bản đồ đã trích xuất.

```python
>>> get_coordinate(('Scrimshawed Whale Tooth', '2A'))
2A
```

## 2. Định dạng toạ độ

Hãy triển khai hàm `convert_coordinate()` nhận một toạ độ ở định dạng "2A" và trả về một `tuple` ở định dạng `("2", "A")`.

```python
>>> convert_coordinate("2A")
("2", "A")
```

## 3. So khớp toạ độ

Hãy triển khai hàm `compare_records()` nhận một cặp `(treasure, coordinate)` và một bản ghi `(location, coordinate, quadrant)` rồi so sánh toạ độ từ mỗi bên.
Trả về **`True`** nếu hai toạ độ "khớp nhau", và trả về **`False`** nếu không khớp.
Định dạng lại toạ độ nếu cần để so sánh chính xác.

```python
>>> compare_records(('Brass Spyglass', '4B'), ('Seaside Cottages', ('1', 'C'), 'blue'))
False

>>> compare_records(('Model Ship in Large Bottle', '8A'), ('Harbor Managers Office', ('8', 'A'), 'purple'))
True
```

## 4. Kết hợp các bản ghi trùng khớp

Hãy triển khai hàm `create_record()` nhận một cặp `(treasure, coordinate)` từ danh sách của Azara và một bản ghi `(location, coordinate, quadrant)` từ danh sách của Rui rồi trả về `(treasure, coordinate, location, coordinate, quadrant)` **nếu hai toạ độ khớp nhau**.
Nếu hai toạ độ *không* khớp nhau, trả về chuỗi **"not a match"**.
Định dạng lại toạ độ nếu cần để so sánh chính xác.

```python
>>> create_record(('Brass Spyglass', '4B'), ('Abandoned Lighthouse', ('4', 'B'), 'Blue'))
('Brass Spyglass', '4B', 'Abandoned Lighthouse', ('4', 'B'), 'Blue')

>>> create_record(('Brass Spyglass', '4B'), ('Seaside Cottages', ('1', 'C'), 'blue'))
"not a match"
```

## 5. "Dọn dẹp" và tạo báo cáo cho tất cả bản ghi

Dọn dẹp các bản ghi đã kết hợp từ Azara và Rui để mỗi bản ghi chỉ còn một bộ toạ độ.
Tạo một báo cáo để họ có thể xem một danh sách duy nhất gồm mọi thứ cần đánh dấu lên bản đồ.
Hãy triển khai hàm `clean_up()` nhận một `tuple` chứa các `tuple` (_mọi thứ từ cả hai danh sách_), lặp qua `tuple` *ngoài*, loại bỏ toạ độ không mong muốn khỏi mỗi `tuple` *trong* và thêm từng mục vào một 'report'.
Định dạng và trả về 'report' sao cho mỗi dòng chứa một bản ghi đã được dọn dẹp.

```python
>>> clean_up((('Brass Spyglass', '4B', 'Abandoned Lighthouse', ('4', 'B'), 'Blue'), ('Vintage Pirate Hat', '7E', 'Quiet Inlet (Island of Mystery)', ('7', 'E'), 'Orange'), ('Crystal Crab', '6A', 'Old Schooner', ('6', 'A'), 'Purple')))

"""
('Brass Spyglass', 'Abandoned Lighthouse', ('4', 'B'), 'Blue')\n
('Vintage Pirate Hat', 'Quiet Inlet (Island of Mystery)', ('7', 'E'), 'Orange')\n
('Crystal Crab', 'Old Schooner', ('6', 'A'), 'Purple')\n
"""
```
