# Giới thiệu

Hàm là đối tượng hạng nhất (*first-class objects*) trong Python, nghĩa là chúng có thể được truyền làm đối số (*argument*) cho các hàm khác.
Decorator là các [hàm bậc cao][hofunc] nhận một hàm khác làm đối số và trả về hàm đó sau khi mở rộng hoặc chỉnh sửa hành vi của nó.
Decorator được định nghĩa giống như bất kỳ hàm nào khác, nhưng được áp dụng ở dòng phía trên hàm mà nó trang trí bằng ký hiệu `@` trước tên decorator (`@my_decorator`).
Mặc dù có thể nhận nhiều đối số, decorator bắt buộc phải nhận _ít nhất_ hàm mà nó đang áp dụng làm đối số.

[hofunc]:https://en.wikipedia.org/wiki/Higher-order_function
