# Hướng dẫn bổ sung

## Tôi nên dùng random hay secrets ở đây?

Kể từ Python 3.6, có hai module khác nhau để tạo số "ngẫu nhiên":

Module có tên [`random`][random] là [_giả ngẫu nhiên_][pseudo-random], nghĩa là nó **không** tạo ra sự ngẫu nhiên thực sự, mà tuân theo một thuật toán _mô phỏng_ sự ngẫu nhiên.
Vì các "số ngẫu nhiên" này được tạo ra thông qua một thuật toán đã biết, nên chúng không thực sự ngẫu nhiên.
Kết quả là, module `random` không phù hợp cho mật mã học và không nên được sử dụng, chính vì nó chỉ là giả ngẫu nhiên.

Module có tên [`secrets`][secrets] tạo ra các số "ngẫu nhiên" [mạnh về mặt mật mã][crypto-strong], cung cấp mức độ bảo mật cao hơn cần thiết cho mật mã học.
Theo nghĩa chặt chẽ nhất, chúng vẫn là giả ngẫu nhiên — nhưng chúng có sự đảm bảo rằng các số được tạo ra là hoàn toàn không thể đoán trước.

Vì đây chỉ là một bài tập thực hành, việc sử dụng module `random` là ổn, nhưng lưu ý rằng **nó sẽ rất không an toàn nếu thực sự được dùng cho mật mã học.**

[crypto-strong]: https://cryptobook.nakov.com/secure-random-generators/secure-random-generators-csprng
[pseudo-random]: https://en.wikipedia.org/wiki/Pseudorandomness
[random]: https://docs.python.org/3/library/random.html
[secrets]: https://docs.python.org/3/library/secrets.html
