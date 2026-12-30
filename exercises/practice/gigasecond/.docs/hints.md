# Gợi ý

## Chung

- Hàm của bạn nên phân tích [đối tượng datetime][datetime] được truyền vào, cộng thêm thời lượng tương ứng với một gigasecond, rồi trả về kết quả.

- Nếu gặp khó khăn, hãy nhớ xem các test case được cung cấp trong tab Tests.
Chúng sẽ giúp bạn hình dung đầu vào và đầu ra mong đợi của hàm.

- Phần lớn thời gian, mã nguồn được đọc nhiều hơn là viết, và một con số lớn có thể gây khó đọc.
Dưới đây là một vài cách giúp các con số lớn trong mã của bạn dễ đọc hơn:

  - Dùng dấu gạch dưới (`_`) trong các literal số giúp tách hàng nghìn, hàng trăm nghìn, hàng triệu, v.v. (_**ví dụ:** `1_000_000` hay `10_100_201_330` dễ đọc hơn nhiều so với `1000000` hay `10100201330`._) Xem [PEP-0515][underscores_notation] để biết thêm thông tin.

  - Ký hiệu khoa học có thể gọn gàng hơn và dễ lướt nhanh khi gặp các con số rất lớn (_**ví dụ:** `1e6`, tức 1 nhân với 10 mũ 6, bằng `1000000`_).
Để biết thêm thông tin, hãy xem tài liệu tham khảo về [ký hiệu khoa học][scientific_notation].

[datetime]: https://docs.python.org/3.9/library/datetime.html#datetime.datetime
[scientific_notation]: https://python-reference.readthedocs.io/en/latest/docs/float/scientific.html
[underscores_notation]: https://peps.python.org/pep-0515/#:~:text=The%20syntax%20would%20be%20the,width%20of%2010%20with%20*%20separator.
