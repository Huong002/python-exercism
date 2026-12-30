# Gợi ý

## Tổng quan

- Một [đối tượng `bytes`][bytes] chứa các **_số nguyên_**, không phải chuỗi gồm một ký tự.
  Các method [`bytes.fromhex()`][bytes-fromhex] và [`bytes.hex()`][bytes-hex] có thể giúp bạn tạo và kiểm tra các chuỗi byte khi thử nghiệm.
- Các [phép toán thao tác bit][bitwise-operations] của Python có thể giúp bạn làm việc với từng bit trong mỗi số nguyên.
  Bạn cũng có thể làm việc với dạng biểu diễn nhị phân; bài tập này không yêu cầu một cách tiếp cận cụ thể nào.
- Các bit 0 ở đầu vẫn thuộc về thông điệp.
  Mỗi byte gốc đóng góp tám bit dữ liệu, ngay cả khi giá trị số của nó bằng không.
- Ranh giới phần dữ liệu bảy bit không phải lúc nào cũng trùng với ranh giới byte tám bit ban đầu.
  Hãy xem xét các ví dụ sáu, bảy và tám byte khi kiểm tra cách mã của bạn xử lý các bit dư và phần đệm.
- Hãy kiểm tra tính chẵn lẻ của mọi byte nhận được, bao gồm cả byte cuối cùng chứa phần đệm.
  Quá trình giải mã cần khôi phục các byte tám bit hoàn chỉnh và loại bỏ các bit đệm còn lại.

[bitwise-operations]: https://docs.python.org/3/library/stdtypes.html#bitwise-operations-on-integer-types
[bytes]: https://docs.python.org/3/library/stdtypes.html#bytes
[bytes-fromhex]: https://docs.python.org/3/library/stdtypes.html#bytes.fromhex
[bytes-hex]: https://docs.python.org/3/library/stdtypes.html#bytes.hex
