# Hướng dẫn

Nhiệm vụ của bạn là, với một sơ đồ cho trước, xác định xem mỗi bạn nhỏ trong lớp mẫu giáo phụ trách những loại cây nào.

Có 12 bạn nhỏ trong lớp:

- Alice, Bob, Charlie, David, Eve, Fred, Ginny, Harriet, Ileana, Joseph, Kincaid, và Larry.

Bốn loại hạt giống khác nhau được trồng:

| Cây    | Ký hiệu trên sơ đồ |
| ------ | ------------------ |
| Grass  | G                  |
| Clover | C                  |
| Radish | R                  |
| Violet | V                  |

Mỗi bạn được phát bốn chậu, hai chậu ở mỗi hàng:

```text
[window][window][window]
........................ # each dot represents a cup
........................
```

Cô giáo phân chậu cho các bé theo thứ tự bảng chữ cái của tên, nghĩa là Alice đứng đầu và Larry đứng cuối.

Dưới đây là một sơ đồ ví dụ biểu diễn các chậu cây của Alice:

```text
[window][window][window]
VR......................
RG......................
```

Ở hàng đầu tiên, gần cửa sổ nhất, cô bé có một cây violet và một cây radish.
Ở hàng thứ hai, cô bé có một cây radish và một cây grass.

Chương trình của bạn sẽ nhận danh sách các cây từ trái sang phải, bắt đầu từ hàng gần cửa sổ nhất.
Từ đó, chương trình cần xác định những cây nào thuộc về từng học sinh.

Ví dụ, nếu khu vườn trông như sau:

```text
[window][window][window]
VRCGVVRVCGGCCGVRGCVCGCGV
VRCCCGCRRGVCGCRVVCVGCGCV
```

Khi hỏi về cây của Alice, chương trình cần trả về:

- Violets, radishes, violets, radishes

Còn khi hỏi về cây của Bob, kết quả sẽ là:

- Clover, grass, clover, clover
