# Hướng dẫn

Nhiệm vụ của bạn là xác định những món đồ nào nên lấy để tối đa hoá tổng giá trị mang theo, trong khi vẫn đảm bảo sức chứa của ba lô.

Các món đồ sẽ được biểu diễn dưới dạng một `list` các món đồ.
Mỗi món đồ có trọng lượng và giá trị.
Tất cả các giá trị đã cho đều dương nghiêm ngặt.
Lhakpa chỉ có thể lấy một món cho mỗi loại.

Ví dụ:

```text
Items: [
  { "weight": 5, "value": 10 },
  { "weight": 4, "value": 40 },
  { "weight": 6, "value": 30 },
  { "weight": 4, "value": 50 }
]

Knapsack Maximum Weight: 10
```

Trong ví dụ trên, món đồ thứ nhất có trọng lượng 5 và giá trị 10, món đồ thứ hai có trọng lượng 4 và giá trị 40, v.v.
Lhakpa nên lấy món đồ thứ hai và thứ tư để tối đa hoá giá trị mang theo, trong trường hợp này là 90.
Cô ấy không thể đạt được giá trị lớn hơn 90 vì ba lô có giới hạn trọng lượng là 10.
