<a id="instructions"></a>
# Hướng dẫn

Nhiệm vụ của bạn là tìm các cây tiềm năng nơi bạn có thể xây nhà trên cây.

Công ty khảo sát cung cấp dữ liệu dưới dạng các lưới thể hiện chiều cao của từng cây.
Các hàng của lưới biểu diễn hướng đông-tây, còn các cột biểu diễn hướng bắc-nam.

Một cây phù hợp phải là cây cao nhất trong hàng của nó, đồng thời là cây thấp nhất trong cột của nó.

Một lưới có thể không có bất kỳ cây phù hợp nào.
Hoặc nó có thể có một, hay thậm chí nhiều cây.

Dưới đây là một lưới có đúng một cây ứng viên.

```text
      ↓
      1  2  3  4
    |-----------
  1 | 9  8  7  8
→ 2 |[5] 3  2  4
  3 | 6  6  7  1
```

- Hàng 2 có các giá trị 5, 3, 2 và 4. Giá trị lớn nhất là 5.
- Cột 1 có các giá trị 9, 5 và 6. Giá trị nhỏ nhất là 5.

Vì vậy, điểm tại `[2, 1]` (hàng: 2, cột: 1) là một vị trí tuyệt vời để làm nhà trên cây.
