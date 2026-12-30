# Hướng dẫn

Trao đổi khoá Diffie-Hellman.

Alice và Bob sử dụng trao đổi khoá Diffie-Hellman để chia sẻ bí mật.
Họ bắt đầu bằng các số nguyên tố, chọn khoá riêng tư, tạo và chia sẻ khoá công khai, sau đó tạo ra một khoá bí mật dùng chung.

## Bước 0

Chương trình kiểm thử cung cấp hai số nguyên tố p và g.

## Bước 1

Alice chọn một khoá riêng tư a lớn hơn 1 và nhỏ hơn p.
Bob cũng làm tương tự để chọn một khoá riêng tư b.

## Bước 2

Alice tính toán khoá công khai A.

    A = gᵃ mod p

Sử dụng cùng p và g, Bob cũng tính toán khoá công khai B từ khoá riêng tư b của mình.

## Bước 3

Alice và Bob trao đổi khoá công khai.
Alice tính toán khoá bí mật s.

    s = Bᵃ mod p

Bob tính toán

    s = Aᵇ mod p

Các phép tính cho ra cùng một kết quả!
Alice và Bob giờ đây đã chia sẻ bí mật s.
