# Hướng dẫn

Nhiệm vụ của bạn là chuyển đổi một số từ 0 đến 31 thành một chuỗi hành động trong cái bắt tay bí mật.

Chuỗi hành động được chọn bằng cách xem năm chữ số ngoài cùng bên phải của số đó sau khi đã chuyển sang dạng nhị phân.
Hãy bắt đầu từ chữ số ngoài cùng bên phải và đi sang trái.

Các hành động tương ứng với từng vị trí chữ số là:

```plaintext
00001 = wink
00010 = double blink
00100 = close your eyes
01000 = jump
10000 = Reverse the order of the operations in the secret handshake.
```

Hãy lấy số `9` làm ví dụ:

- 9 trong hệ nhị phân là `1001`.
- Chữ số ngoài cùng bên phải là 1, nên hành động đầu tiên là `wink`.
- Đi sang trái, chữ số tiếp theo là 0, nên không có hành động nháy mắt hai lần.
- Đi sang trái tiếp, chữ số tiếp theo là 0, nên bạn vẫn mở mắt.
- Đi sang trái tiếp, chữ số tiếp theo là 1, nên bạn nhảy lên.

Đó là chữ số cuối cùng, nên mật mã cuối cùng là:

```plaintext
wink, jump
```

Cho trước số 26, tức là `11010` trong hệ nhị phân, chúng ta có các hành động sau:

- double blink
- jump
- đảo ngược các hành động

Do đó, cái bắt tay bí mật cho số 26 là:

```plaintext
jump, double blink
```

~~~~exercism/note
Nếu bạn không chắc hệ nhị phân là gì hoặc nó hoạt động như thế nào, hãy xem [hướng dẫn về hệ nhị phân này][intro-to-binary].

[intro-to-binary]: https://medium.com/basecs/bits-bytes-building-with-binary-13cb4289aafa
~~~~
