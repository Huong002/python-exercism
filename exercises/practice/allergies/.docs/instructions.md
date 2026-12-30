# Hướng dẫn

Cho điểm dị ứng của một người, hãy xác định xem họ có bị dị ứng với một món cụ thể hay không, và liệt kê toàn bộ danh sách dị ứng của họ.

Một bài xét nghiệm dị ứng cho ra một điểm số duy nhất chứa thông tin về tất cả các loại dị ứng mà người đó mắc phải (trong phạm vi được xét nghiệm).

Danh sách các tác nhân (và giá trị tương ứng) được xét nghiệm gồm:

- trứng (1)
- đậu phộng (2)
- hải sản có vỏ (4)
- dâu tây (8)
- cà chua (16)
- sô cô la (32)
- phấn hoa (64)
- mèo (128)

Vì vậy, nếu Tom dị ứng với đậu phộng và sô cô la, anh ấy có điểm số là 34.

Bây giờ, chỉ với điểm số 34 đó, chương trình của bạn cần cho biết:

- Tom có dị ứng với bất kỳ tác nhân nào trong danh sách trên hay không.
- Tất cả các tác nhân mà Tom bị dị ứng.

Lưu ý: một điểm số có thể bao gồm các tác nhân **không** nằm trong danh sách trên (tức là các tác nhân có điểm 256, 512, 1024, v.v.).
Chương trình của bạn nên bỏ qua những thành phần đó của điểm số.
Ví dụ, nếu điểm dị ứng là 257, chương trình của bạn chỉ nên báo dị ứng với trứng (1).
