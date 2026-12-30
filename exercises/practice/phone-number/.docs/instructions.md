# Hướng dẫn

Làm sạch các số điện thoại để có thể gửi tin nhắn SMS cho chúng.

**Kế hoạch đánh số Bắc Mỹ (NANP)** là hệ thống đánh số điện thoại được nhiều quốc gia ở Bắc Mỹ sử dụng như Hoa Kỳ, Canada hoặc Bermuda.
Tất cả các quốc gia dùng NANP đều có chung mã quốc gia quốc tế: `1`.

Số NANP gồm mười chữ số, bao gồm mã vùng Kế hoạch đánh số (Numbering Plan Area) dài ba chữ số, thường gọi là _mã vùng_, theo sau là số nội hạt dài bảy chữ số.
Ba chữ số đầu của số nội hạt là _mã tổng đài_, theo sau là bốn chữ số duy nhất gọi là _số thuê bao_.

Định dạng này thường được biểu diễn là

```text
NXX NXX-XXXX
```

trong đó `N` là bất kỳ chữ số nào từ 2 đến 9 và `X` là bất kỳ chữ số nào từ 0 đến 9.

Đôi khi chúng còn có tiền tố mã quốc gia (được biểu diễn là `1` hoặc `+1`).

Nhiệm vụ của bạn là làm sạch các số điện thoại có định dạng khác nhau bằng cách xoá dấu câu và mã quốc gia nếu có.

Ví dụ, các đầu vào

- `+1 (613)-995-0253`
- `613-995-0253`
- `1 613 995 0253`
- `613.995.0253`

đều phải tạo ra đầu ra

`6139950253`

**Lưu ý:** Vì bài tập này chỉ xử lý các số điện thoại dùng ở các quốc gia thuộc NANP, chỉ 1 được xem là mã quốc gia hợp lệ.