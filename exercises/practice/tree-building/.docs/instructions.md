# Hướng dẫn

Tái cấu trúc một thuật toán xây dựng cây.

Một số diễn đàn web có bố cục dạng cây, nhờ đó các bài viết được hiển thị theo cấu trúc cây.
Tuy nhiên, các bài viết thường được lưu trong cơ sở dữ liệu dưới dạng một tập hợp bản ghi chưa được sắp xếp.
Vì vậy, khi hiển thị bài viết cho người dùng, cấu trúc cây phải được tái dựng lại.

Nhiệm vụ của bạn là tái cấu trúc một đoạn mã hoạt động đúng nhưng chậm và khó đọc, dùng để triển khai logic xây dựng cây cho các bản ghi có mức trừu tượng (*abstraction*) cao.
Các bản ghi chỉ chứa một số ID và một số ID cha.
Số ID luôn nằm trong khoảng từ 0 (bao gồm) đến độ dài của danh sách bản ghi (không bao gồm).
Mọi bản ghi đều có ID cha nhỏ hơn ID của chính nó, ngoại trừ bản ghi gốc có ID cha bằng đúng ID của chính nó.

Ví dụ về một cây:

```text
root (ID: 0, parent ID: 0)
|-- child1 (ID: 1, parent ID: 0)
|    |-- grandchild1 (ID: 2, parent ID: 1)
|    +-- grandchild2 (ID: 4, parent ID: 1)
|-- child2 (ID: 3, parent ID: 0)
|    +-- grandchild3 (ID: 6, parent ID: 3)
+-- child3 (ID: 5, parent ID: 0)
```
