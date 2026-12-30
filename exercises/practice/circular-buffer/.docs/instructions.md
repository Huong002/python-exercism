# Hướng dẫn

Bộ đệm vòng (*circular buffer*, *cyclic buffer* hay *ring buffer*) là một cấu trúc dữ liệu sử dụng một bộ đệm đơn có kích thước cố định như thể hai đầu của nó được nối liền với nhau.

Ban đầu, một bộ đệm vòng luôn trống và có độ dài định sẵn.
Ví dụ, đây là một bộ đệm gồm 7 phần tử:

```text
[ ][ ][ ][ ][ ][ ][ ]
```

Giả sử giá trị 1 được ghi vào giữa bộ đệm (vị trí bắt đầu chính xác không quan trọng trong bộ đệm vòng):

```text
[ ][ ][ ][1][ ][ ][ ]
```

Sau đó, giả sử có hai phần tử nữa được thêm vào — 2 & 3 — nối tiếp ngay sau số 1:

```text
[ ][ ][ ][1][2][3][ ]
```

Nếu tiếp theo có hai phần tử bị xoá khỏi bộ đệm, các giá trị cũ nhất bên trong bộ đệm sẽ bị loại bỏ.
Trong trường hợp này, hai phần tử bị xoá là 1 & 2, chỉ còn lại số 3 trong bộ đệm:

```text
[ ][ ][ ][ ][ ][3][ ]
```

Nếu bộ đệm có 7 phần tử thì nó đã hoàn toàn đầy:

```text
[5][6][7][8][9][3][4]
```

Khi bộ đệm đầy, một lỗi sẽ được phát sinh để cảnh báo phía gọi rằng các thao tác ghi tiếp theo sẽ bị chặn cho đến khi có ô trống.

Khi bộ đệm đầy, phía gọi có thể chọn ghi đè dữ liệu cũ nhất bằng một thao tác ghi ép buộc.
Trong trường hợp này, hai phần tử nữa — A & B — được thêm vào và ghi đè lên 3 & 4:

```text
[5][6][7][8][9][A][B]
```

3 & 4 đã được thay thế bằng A & B, khiến 5 giờ đây trở thành dữ liệu cũ nhất trong bộ đệm.
Cuối cùng, nếu hai phần tử được lấy ra thì giá trị trả về sẽ là 5 & 6, để lại bộ đệm như sau:

```text
[ ][ ][7][8][9][A][B]
```

Vì đang có chỗ trống, nếu phía gọi tiếp tục dùng thao tác ghi đè để lưu C & D thì hai ô trống từng lưu 5 & 6 trước đó sẽ được sử dụng, chứ không phải vị trí của 7 & 8.
7 vẫn là phần tử cũ nhất và bộ đệm một lần nữa bị đầy.

```text
[C][D][7][8][9][A][B]
```
