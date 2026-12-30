# Hướng dẫn bổ sung

## Tôi nên dùng random hay secrets ở đây?

Tính từ Python 3.6, có hai module khác nhau để tạo các số "ngẫu nhiên":

Module [`random`][random] là [_giả ngẫu nhiên_][pseudo-random] (*pseudo-random*), nghĩa là nó **không** tạo ra sự ngẫu nhiên thực sự, mà tuân theo một thuật toán _mô phỏng_ sự ngẫu nhiên.
Vì các "số ngẫu nhiên" này được tạo ra bằng một thuật toán đã biết, chúng không thực sự ngẫu nhiên.
Do đó, module `random` không phù hợp cho mật mã học và không nên dùng cho mục đích đó, chính vì tính chất giả ngẫu nhiên của nó.

Module [`secrets`][secrets] tạo ra các số "ngẫu nhiên" [mạnh về mặt mật mã][crypto-strong] để đáp ứng yêu cầu bảo mật cao hơn của mật mã học.
Về mặt chặt chẽ nhất, chúng vẫn là giả ngẫu nhiên — nhưng chúng có sự đảm bảo rằng các số được tạo ra là hoàn toàn không thể đoán trước.

Vì đây chỉ là một bài tập thực hành, bạn có thể dùng module `random`, nhưng hãy lưu ý rằng **nó sẽ rất mất an toàn nếu thực sự được dùng cho mật mã học.**

[crypto-strong]: https://cryptobook.nakov.com/secure-random-generators/secure-random-generators-csprng
[pseudo-random]: https://en.wikipedia.org/wiki/Pseudorandomness
[random]: https://docs.python.org/3/library/random.html
[secrets]: https://docs.python.org/3/library/secrets.html
