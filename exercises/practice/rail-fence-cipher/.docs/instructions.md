# Hướng dẫn

Hãy triển khai mã hoá và giải mã cho mật mã hàng rào (rail fence cipher).

Mật mã hàng rào là một dạng mật mã hoán vị, lấy tên theo cách mà nó được mã hoá.
Nó đã được người Hy Lạp cổ đại sử dụng từ xa xưa.

Trong mật mã hàng rào, thông điệp được viết xuống dọc theo các "thanh rào" liên tiếp của một hàng rào tưởng tượng, rồi di chuyển lên trên khi chạm đáy (như hình zic-zac).
Cuối cùng, thông điệp sẽ được đọc ra theo từng hàng.

Ví dụ, sử dụng ba "thanh rào" và thông điệp "WE ARE DISCOVERED FLEE AT ONCE", người mã hoá viết ra:

```text
W . . . E . . . C . . . R . . . L . . . T . . . E
. E . R . D . S . O . E . E . F . E . A . O . C .
. . A . . . I . . . V . . . D . . . E . . . N . .
```

Sau đó đọc ra:

```text
WECRLTEERDSOEEFEAOCAIVDEN
```

Để giải mã một thông điệp, bạn lấy hình dạng zic-zac và điền bản mã dọc theo các hàng.

```text
? . . . ? . . . ? . . . ? . . . ? . . . ? . . . ?
. ? . ? . ? . ? . ? . ? . ? . ? . ? . ? . ? . ? .
. . ? . . . ? . . . ? . . . ? . . . ? . . . ? . .
```

Hàng đầu tiên có bảy vị trí có thể điền bằng "WECRLTE".

```text
W . . . E . . . C . . . R . . . L . . . T . . . E
. ? . ? . ? . ? . ? . ? . ? . ? . ? . ? . ? . ? .
. . ? . . . ? . . . ? . . . ? . . . ? . . . ? . .
```

Bây giờ hàng thứ 2 nhận "ERDSOEEFEAOC".

```text
W . . . E . . . C . . . R . . . L . . . T . . . E
. E . R . D . S . O . E . E . F . E . A . O . C .
. . ? . . . ? . . . ? . . . ? . . . ? . . . ? . .
```

Để lại "AIVDEN" cho hàng cuối cùng.

```text
W . . . E . . . C . . . R . . . L . . . T . . . E
. E . R . D . S . O . E . E . F . E . A . O . C .
. . A . . . I . . . V . . . D . . . E . . . N . .
```

Nếu bây giờ bạn đọc dọc theo hình zic-zac, bạn sẽ đọc được thông điệp gốc.
