# Hướng dẫn

Cài đặt các thao tác cơ bản trên `list`.

Trong các ngôn ngữ lập trình hàm (*functional languages*), các thao tác trên `list` như `length`, `map`, và `reduce` rất phổ biến.
Hãy cài đặt một loạt các thao tác cơ bản trên `list` mà không dùng các hàm có sẵn.

Số lượng và tên chính xác của các thao tác cần cài đặt sẽ phụ thuộc vào từng track để tránh xung đột với tên có sẵn, nhưng các thao tác chung bạn sẽ cài đặt bao gồm:

- `append` (_cho hai `list`, thêm tất cả phần tử của `list` thứ hai vào cuối `list` thứ nhất_);
- `concatenate` (_cho một loạt `list`, gộp tất cả phần tử trong mọi `list` thành một `list` phẳng duy nhất_);
- `filter` (_cho một hàm điều kiện (*predicate*) và một `list`, trả về `list` gồm tất cả phần tử mà `predicate(item)` là True_);
- `length` (_cho một `list`, trả về tổng số phần tử bên trong nó_);
- `map` (_cho một hàm và một `list`, trả về `list` gồm kết quả khi áp dụng `function(item)` lên tất cả phần tử_);
- `foldl` (_cho một hàm, một `list`, và một giá trị tích luỹ ban đầu, gộp (reduce) từng phần tử vào giá trị tích luỹ từ trái sang phải_);
- `foldr` (_cho một hàm, một `list`, và một giá trị tích luỹ ban đầu, gộp (reduce) từng phần tử vào giá trị tích luỹ từ phải sang trái_);
- `reverse` (_cho một `list`, trả về một `list` chứa tất cả phần tử ban đầu nhưng theo thứ tự ngược lại_).

Lưu ý rằng thứ tự truyền các đối số (*argument*) vào các hàm gộp (`foldl`, `foldr`) là rất quan trọng.
