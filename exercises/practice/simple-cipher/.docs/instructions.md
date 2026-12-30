# Hướng dẫn

Hãy cài đặt [mật mã Vigenère][wiki] (*Vigenère cipher*).
Mật mã Vigenère là một mật mã thay thế đơn giản.

## Thuật ngữ mật mã học

Mật mã (*cipher*) là một thuật toán được dùng để mã hoá một chuỗi.
Chuỗi chưa mã hoá được gọi là _bản rõ_ (*plaintext*) và chuỗi đã mã hoá được gọi là _bản mã_ (*ciphertext*).
Việc chuyển đổi từ bản rõ sang bản mã được gọi là _mã hoá_ (*encoding*), còn quá trình ngược lại được gọi là _giải mã_ (*decoding*).

Trong một _mật mã thay thế_ (*substitution cipher*), mỗi chữ cái của bản rõ được thay bằng một chữ cái của bản mã, được tính toán dựa trên một _khoá_ (*key*).
(Lưu ý rằng chữ cái thay thế có thể giống với chữ cái ban đầu.)

## Chi tiết mã hoá

Trong mật mã này, khoá là một chuỗi các chữ cái viết thường, chẳng hạn như `"abcd"`.
Mỗi chữ cái của bản rõ được _dịch chuyển_ hoặc _xoay_ đi một khoảng cách dựa trên chữ cái tương ứng trong khoá.
Chữ `"a"` trong khoá có nghĩa là dịch chuyển 0 (tức là không dịch chuyển).
Chữ `"b"` trong khoá có nghĩa là dịch chuyển 1.
Chữ `"c"` trong khoá có nghĩa là dịch chuyển 2, và cứ thế tiếp tục.

Chữ cái đầu tiên của bản rõ dùng chữ cái đầu tiên của khoá, chữ cái thứ hai của bản rõ dùng chữ cái thứ hai của khoá, và cứ thế tiếp tục.
Nếu bạn dùng hết chữ cái trong khoá trước khi hết chữ cái trong bản rõ, hãy bắt đầu lại từ đầu khoá.

Nếu khoá chỉ chứa một chữ cái lặp lại, chẳng hạn như `"dddddd"`, thì tất cả chữ cái của bản rõ đều được dịch chuyển cùng một khoảng cách (ba trong ví dụ này), khiến nó giống hệt mật mã xoay vòng (*rotational cipher*) hoặc mật mã dịch chuyển (đôi khi gọi là mật mã Caesar).
Ví dụ: bản rõ `"iamapandabear"` sẽ trở thành `"ldpdsdqgdehdu"`.

Nếu khoá chỉ chứa chữ cái `"a"` (một hoặc nhiều lần), khoảng cách dịch chuyển bằng 0 và bản mã giống hệt bản rõ.

Tuy nhiên, thông thường khoá sẽ phức tạp hơn thế!
Nếu khoá là `"abcd"` thì các chữ cái của bản rõ sẽ được dịch chuyển đi các khoảng cách lần lượt là 0, 1, 2 và 3.
Nếu bản rõ là `"hello"`, chúng ta cần 5 bước dịch chuyển nên khoá sẽ quay vòng lại, cho ra các khoảng cách dịch chuyển là 0, 1, 2, 3 và 0.
Áp dụng các bước dịch chuyển đó cho các chữ cái của `"hello"`, chúng ta thu được `"hfnoo"`.

## Khoá ngẫu nhiên

Nếu không có khoá nào được cung cấp, hãy tạo một khoá gồm ít nhất 100 chữ cái viết thường ngẫu nhiên từ bảng chữ cái Latinh.

[wiki]: https://en.wikipedia.org/wiki/Vigen%C3%A8re_cipher
