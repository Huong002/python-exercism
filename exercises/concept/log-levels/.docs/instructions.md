# Hướng dẫn

Trong bài tập này, bạn sẽ xử lý các thông điệp log với sáu mức độ nghiêm trọng.

Mỗi dòng log là một chuỗi có định dạng như sau: `"[<LVL>]: <MESSAGE>"`.

Đây là các mức log khác nhau:

| LEVEL     | LVL   |
| --------- | ----- |
| `Trace`   | `TRC` |
| `Debug`   | `DBG` |
| `Info`    | `INF` |
| `Warning` | `WRN` |
| `Error`   | `ERR` |
| `Fatal`   | `FTL` |

## 1. Phân tích mức log

Hãy định nghĩa một enum `LogLevel` có sáu phần tử tương ứng với các mức log ở trên.
Tiếp theo, định nghĩa hàm `parse_log_level` nhận thông điệp log làm tham số (*parameter*) và trả về thành viên enum tương ứng với mức của nó.

```python
parse_log_level("[INF]: File deleted")
#=> LogLevel.Info
```

## 2. Hỗ trợ mức log không xác định

Không may là thỉnh thoảng xuất hiện một số thông điệp log có mức độ nghiêm trọng _không xác định_.
Để xử lý gọn gàng các thông điệp log "bí ẩn" này trong hàm `parse_log_level`, hãy thêm thành viên `Unknown` vào enum `LogLevel` để trả về khi phân tích một mức log không xác định:

```python
parse_log_level("[XYZ]: Overly specific, out of context message")
#=> LogLevel.Unknown
```

## 3. Chuyển thông điệp log sang định dạng ngắn

Mức log của một dòng log khá dài dòng.
Để giảm dung lượng lưu trữ các thông điệp log, một định dạng ngắn được quy định: `"[<CODE_LEVEL>]:<MESSAGE>"`.

Mã mức log tuân theo ánh xạ đơn giản sau:

| LEVEL     | CODE |
| --------- | ---- |
| `Trace`   | `0`  |
| `Debug`   | `1`  |
| `Info`    | `4`  |
| `Warning` | `5`  |
| `Error`   | `6`  |
| `Fatal`   | `7`  |
| `Unknown` | `42` |

Hãy định nghĩa hàm `convert_to_short_log()` nhận hai tham số:

1. Mức log - Mức log của log được gửi, ví dụ: `LogLevel.Error`.
2. Thông điệp log - Thông điệp có kiểu `str`.

```python
convert_to_short_log(LogLevel.Error, "Stack overflow")
# => "6:Stack overflow"
```

## 4. Tạo bí danh (*alias*)

Có vẻ như người dùng đã tạo các log cho `LogLevel.Warn` thay vì `LogLevel.Warning`.
Hãy tạo một `alias` cho `LogLevel.Warning` và trả về thành viên bí danh mới trong hàm `get_warn_alias`.

Bạn có thể làm điều này ngay trên cùng lớp enum `LogLevel` đã định nghĩa ở đầu file.
Cả hai LogLevel đều phải trỏ tới cùng một giá trị: `"WRN"`.

```python
get_warn_alias()
#=> LogLevel.Warn

get_warn_alias() == LogLevel.Warning
#=> True
```

## 5. Tất cả tên và giá trị thành viên

Hãy định nghĩa hàm `get_members()`.

Hàm này cần trả về một `list` gồm các `tuple` `(name, value)` chứa tất cả các thành viên của enum `LogLevel`.

```python
get_members()
#=> [('Trace', 'TRC'), ('Debug', 'DBG'), ('Info', 'INF'), ('Warning', 'WRN'),
# ('Error', 'ERR'), ('Fatal', 'FTL'), ('Unknown', 'UKN')]
```
