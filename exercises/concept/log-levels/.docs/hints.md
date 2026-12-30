# Gợi ý

## Tổng quan

- [Tài liệu Python: Enum](https://docs.python.org/3/library/enum.html)

## 1. Phân tích mức log

- Dùng [`str.split`](https://www.w3schools.com/python/ref_string_split.asp) để trích xuất mức log từ thông điệp.
- Với phần chuỗi đã trích xuất, hãy truy cập và trả về thành viên enum bằng `LogLevel(string)`.

## 2. Hỗ trợ mức log không xác định

- Tạo một thành viên mức log mới tên là Unknown trong enum hiện có.
- Kiểm tra xem phần chuỗi đã trích xuất có phải là một giá trị của enum `LogLevel` hay không.
- Nếu giá trị không khớp với bất kỳ giá trị thành viên enum nào, hãy trả về thành viên Unknown của `LogLevel`.

## 3. Chuyển dòng log sang định dạng ngắn

- Tìm mã (một số nguyên) của mức log dựa trên mức log đó; có nhiều cách giải như dùng câu lệnh (*statement*) `if`, một enum khác, hoặc bất kỳ cách nào khác.
- Dùng định dạng chuỗi để trả về mã mức và thông điệp đúng định dạng.

## 4. Tạo bí danh (*alias*)

- Tạo thành viên bí danh mới tên là Warn trong enum hiện có.
- Trả về thành viên vừa tạo.

## 5. Tất cả tên và giá trị thành viên

- Lặp qua tất cả các thành viên của enum và trả về một `list` gồm các `tuple`.
- `tuple` có thể được tạo bằng `(item1, item2)`.
- Tên và giá trị của enum có thể được truy cập qua `member.name` và `member.value`.
- Trả về `list` chứa tất cả các `tuple`.
