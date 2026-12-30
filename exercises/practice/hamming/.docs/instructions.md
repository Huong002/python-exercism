# Hướng dẫn

Hãy tính khoảng cách Hamming giữa hai chuỗi DNA.

Chúng ta đọc DNA bằng các chữ cái C, A, G và T.
Hai chuỗi có thể trông như thế này:

    GAGCCTACTAACGGGAT
    CATCGTAATGACGGCCT
    ^ ^ ^  ^ ^    ^^

Chúng có 7 điểm khác biệt, và do đó khoảng cách Hamming là 7.

## Ghi chú triển khai

Khoảng cách Hamming chỉ được định nghĩa cho các chuỗi có cùng độ dài, vì vậy mọi nỗ lực tính toán nó giữa các chuỗi có độ dài khác nhau đều không được phép thành công.
