# Phụ lục hướng dẫn

## Đọc và viết các con số dài

Mã nguồn thường được _đọc_ nhiều hơn là viết, và việc đọc một con số lớn/dài nằm lẫn trong văn bản có thể khá vất vả.
Dưới đây là hai cách giúp các con số dễ đọc hơn:

1. Dùng dấu gạch dưới trong các literal số.
`1_000_000` dễ đọc hơn `1000000`, và `10_100_201_330` dễ lướt qua hơn `10100201330`.
Để biết thêm thông tin, hãy xem [PEP-0515][underscores_notation].

2. Dùng ký hiệu số mũ hoặc ký hiệu khoa học.
Ký tự e (hoặc E) theo sau bởi một số nguyên biểu diễn luỹ thừa của 10 mà số đứng trước e sẽ được nhân với (_**ví dụ:** `1e6`, tức 1 nhân với 10 mũ 6, bằng `1000000`_).
Để biết thêm chi tiết, hãy xem tài liệu tham khảo về [ký hiệu khoa học][scientific_notation].


## Ngày và giờ trong Python

Bài tập này khám phá các đối tượng trong module `datetime` của Python:

- [Tài liệu chính thức của Python về module datetime][datetime]
- [Các đối tượng datetime][datetime.datetime]
- [Các đối tượng timedelta][datetime.timedelta]

[datetime.datetime]: https://docs.python.org/3.9/library/datetime.html#datetime.datetime
[datetime.timedelta]: https://docs.python.org/3.9/library/datetime.html#timedelta-objects
[datetime]: https://docs.python.org/3.9/library/datetime.html#module-datetime
[scientific_notation]: https://python-reference.readthedocs.io/en/latest/docs/float/scientific.html
[underscores_notation]: https://peps.python.org/pep-0515/#:~:text=The%20syntax%20would%20be%20the,width%20of%2010%20with%20*%20separator.
