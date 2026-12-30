# Hướng dẫn

Nhiệm vụ của bạn là thêm số lượng mìn vào các ô trống trên một bàn cờ Minesweeper đã hoàn chỉnh.
Bản thân bàn cờ là một hình chữ nhật gồm các ô trống (`' '`) hoặc có mìn (`'*'`).

Với mỗi ô trống, hãy đếm số lượng mìn nằm liền kề với nó (theo chiều ngang, chiều dọc, đường chéo).
Nếu ô trống không có mìn liền kề, hãy giữ nguyên ô đó trống.
Ngược lại, hãy thay thế ô đó bằng số lượng mìn liền kề.

Ví dụ, bạn có thể nhận được một bàn cờ 5 x 4 như sau (các ô trống ở đây được biểu diễn bằng ký tự '·' để hiển thị trên màn hình):

```text
·*·*·
··*··
··*··
·····
```

Mã nguồn của bạn cần chuyển đổi nó thành:

```text
1*3*1
13*31
·2*2·
·111·
```
