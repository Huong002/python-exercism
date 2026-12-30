<a id="instructions"></a>
# Hướng dẫn

Nhiệm vụ của bạn là thêm số lượng hoa vào các ô trống trong một khu vườn Flower Field đã hoàn thành.
Bản thân khu vườn là một bảng hình chữ nhật gồm các ô trống (`' '`) hoặc ô có hoa (`'*'`).

Với mỗi ô trống, hãy đếm số bông hoa nằm liền kề với nó (theo chiều ngang, dọc, chéo).
Nếu ô trống không có bông hoa nào liền kề, hãy giữ nguyên ô trống đó.
Ngược lại, hãy thay thế nó bằng số lượng hoa liền kề.

Ví dụ, bạn có thể nhận được một bảng 5 x 4 như sau (các ô trống ở đây được biểu diễn bằng ký tự '·' để dễ hiển thị trên màn hình):

```text
·*·*·
··*··
··*··
·····
```

Mã nguồn của bạn cần chuyển đổi bảng đó thành dạng này:

```text
1*3*1
13*31
·2*2·
·111·
```
