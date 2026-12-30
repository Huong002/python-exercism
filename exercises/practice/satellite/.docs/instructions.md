# Hướng dẫn

Hãy tưởng tượng bạn cần truyền một cây nhị phân (*binary tree*) tới một vệ tinh đang tiếp cận Alpha Centauri với băng thông hạn chế.
Vì cây không có phần tử lặp lại nên nó có thể được biểu diễn duy nhất bởi [phép duyệt tiền thứ tự và trung thứ tự][wiki].

Hãy viết phần mềm cho vệ tinh để tái tạo lại cây từ các phép duyệt này.

Phép duyệt tiền thứ tự (*pre-order traversal*) đọc giá trị của nút hiện tại trước (do đó có chữ "tiền" / "pre") khi đọc cây con bên trái theo tiền thứ tự.
Sau đó, cây con bên phải được đọc theo tiền thứ tự.

Phép duyệt trung thứ tự (*in-order traversal*) đọc cây con bên trái theo trung thứ tự, sau đó đến nút hiện tại, và cuối cùng là cây con bên phải theo trung thứ tự.
Tức là theo thứ tự từ trái sang phải.

Ví dụ, phép duyệt tiền thứ tự của cây này là [a, i, x, f, r].
Phép duyệt trung thứ tự của cây này là [i, a, f, x, r].

```text
  a
 / \
i   x
   / \
  f   r
```

Lưu ý: phần tử đầu tiên trong phép duyệt tiền thứ tự luôn là nút gốc.

[wiki]: https://en.wikipedia.org/wiki/Tree_traversal
