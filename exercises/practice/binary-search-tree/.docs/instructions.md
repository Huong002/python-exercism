# Hướng dẫn

Chèn và tìm kiếm các con số trong một cây nhị phân.

Khi chúng ta cần biểu diễn dữ liệu đã sắp xếp, mảng (*array*) không phải là một cấu trúc dữ liệu tốt.

Giả sử chúng ta có mảng `[1, 3, 4, 5]`, và chúng ta thêm 2 vào để nó trở thành `[1, 3, 4, 5, 2]`.
Bây giờ chúng ta phải sắp xếp lại toàn bộ mảng!
Chúng ta có thể cải thiện điều này bằng cách nhận ra rằng mình chỉ cần chừa chỗ cho phần tử mới `[1, nil, 3, 4, 5]`, rồi thêm phần tử đó vào chỗ trống vừa tạo.
Tuy nhiên, việc này vẫn đòi hỏi chúng ta phải dịch chuyển nhiều phần tử xuống một vị trí.

Ngược lại, Cây tìm kiếm nhị phân (*Binary Search Tree*) có thể thao tác trên dữ liệu đã sắp xếp hiệu quả hơn nhiều.

Một cây tìm kiếm nhị phân bao gồm một chuỗi các nút (*node*) được kết nối với nhau.
Mỗi nút chứa một mẩu dữ liệu (ví dụ: số 3), một biến tên là `left`, và một biến tên là `right`.
Hai biến `left` và `right` trỏ tới `nil`, hoặc tới các nút khác.
Vì những nút khác này lại có các nút khác bên dưới chúng, chúng ta nói rằng hai biến trái và phải đang trỏ tới các cây con (*subtree*).
Mọi dữ liệu trong cây con bên trái đều nhỏ hơn hoặc bằng dữ liệu của nút hiện tại, và mọi dữ liệu trong cây con bên phải đều lớn hơn dữ liệu của nút hiện tại.

Ví dụ, nếu chúng ta có một nút chứa dữ liệu 4, và thêm dữ liệu 2, cây của chúng ta sẽ trông như thế này:

![Đồ thị với nút gốc 4 và một nút con 2.](https://assets.exercism.org/images/exercises/binary-search-tree/tree-4-2.svg)

```text
      4
     /
    2
```

Nếu sau đó chúng ta thêm 6, nó sẽ trông như thế này:

![Đồ thị với nút gốc 4 và hai nút con 2 và 6.](https://assets.exercism.org/images/exercises/binary-search-tree/tree-4-2-6.svg)

```text
      4
     / \
    2   6
```

Nếu sau đó chúng ta thêm 3, nó sẽ trông như thế này:

![Đồ thị với nút gốc 4, hai nút con 2 và 6, và một nút cháu 3.](https://assets.exercism.org/images/exercises/binary-search-tree/tree-4-2-6-3.svg)

```text
       4
     /   \
    2     6
     \
      3
```

Và nếu sau đó chúng ta thêm 1, 5, và 7, nó sẽ trông như thế này:

![Đồ thị với nút gốc 4, hai nút con 2 và 6, và bốn nút cháu 1, 3, 5 và 7.](https://assets.exercism.org/images/exercises/binary-search-tree/tree-4-2-6-1-3-5-7.svg)

```text
          4
        /   \
       /     \
      2       6
     / \     / \
    1   3   5   7
```

## Nguồn ảnh

Các hình ảnh được tạo bởi [habere-et-dispertire][habere-et-dispertire] sử dụng [PGF/TikZ][pgf-tikz] của Till Tantau.

[habere-et-dispertire]: https://exercism.org/profiles/habere-et-dispertire
[pgf-tikz]: https://en.wikipedia.org/wiki/PGF/TikZ
