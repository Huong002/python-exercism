# Kiểm thử

Chúng ta sử dụng [pytest][Pytest: Getting Started Guide] làm công cụ chạy kiểm thử trên trang web.
Bạn sẽ cần cài đặt `pytest` trên môi trường phát triển của mình nếu muốn chạy các bài kiểm thử cho lộ trình Python ở môi trường cục bộ.
Bạn cũng nên cài đặt plugin `pytest` sau:

- [pytest-cache][pytest-cache]

Bạn có thể tìm thêm thông tin chi tiết trong [hướng dẫn kiểm thử Python][Python track tests page] trên trang web của chúng ta.

### Chạy kiểm thử

Để chạy các bài kiểm thử đi kèm, hãy điều hướng đến thư mục chứa bài tập bằng lệnh `cd` trong terminal (_thay `<exercise-folder-location>` bên dưới bằng đường dẫn của bạn_).
Các tệp kiểm thử thường có đuôi `_test.py`, và cũng chính là các bài kiểm thử được chạy trên trang web khi bạn tải lời giải lên.

#### Linux/MacOS

```bash
$ cd <path/to/exercise-folder-location>
```

#### Windows

```powershell
PS C:\Users\foobar> cd <path\to\exercise-folder-location>
```

<br>

Tiếp theo, chạy lệnh `pytest` trong terminal, thay `<exercise_test.py>` bằng tên tệp kiểm thử:

#### Linux/MacOS

```bash
$ python3 -m pytest -o markers=task <exercise_test.py>
==================== 7 passed in 0.08s ====================
```

#### Windows

```powershell
PS C:\Users\foobar> py -m pytest -o markers=task <exercise_test.py>
==================== 7 passed in 0.08s ====================
```

### Các tuỳ chọn thông dụng

- `-o` : ghi đè `pytest.ini` mặc định (_bạn có thể dùng tuỳ chọn này để tránh cảnh báo về marker_).
- `-v` : bật chế độ đầu ra chi tiết.
- `-x` : dừng chạy kiểm thử ngay ở lỗi đầu tiên.
- `--ff` : chạy lại các bài kiểm thử thất bại từ lần chạy trước đó trước khi chạy các ca kiểm thử khác.

Để xem thêm các tuỳ chọn khác, hãy dùng lệnh `python3 -m pytest -h` hoặc `py -m pytest -h`.

### Khắc phục cảnh báo

Nếu bạn không dùng `pytest -o markers=task` khi gọi `pytest`, bạn có thể gặp cảnh báo `PytestUnknownMarkWarning` đối với các bài kiểm thử sử dụng cú pháp mới của chúng ta:

```bash
PytestUnknownMarkWarning: Unknown pytest.mark.task - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/mark.html
```

Để tránh phải gõ `pytest -o markers=task` cho mỗi lần chạy kiểm thử, bạn có thể dùng tệp cấu hình `pytest.ini`.
Chúng ta đã tạo sẵn một tệp mà bạn có thể tải về từ thư mục gốc của lộ trình Python: [pytest.ini][pytest.ini].

Bạn cũng có thể tự tạo tệp `pytest.ini` với nội dung sau:

```ini
[pytest]
markers =
    task: A concept exercise task.
```

Việc đặt tệp `pytest.ini` trong thư mục *gốc* hoặc thư mục *làm việc* của các bài tập lộ trình Python sẽ đăng ký các marker và ngừng hiển thị cảnh báo.
Bạn có thể tìm thêm thông tin về các marker của pytest trong tài liệu `pytest` về [đánh dấu các hàm kiểm thử][pytest: marking test functions with attributes] và tài liệu `pytest` về [làm việc với các marker tuỳ chỉnh][pytest: working with custom markers].

Bạn có thể tìm thêm thông tin về cách tuỳ chỉnh cấu hình pytest trong tài liệu `pytest` về [định dạng tệp cấu hình][pytest: configuration file formats].

### Mở rộng IDE hoặc trình soạn thảo mã của bạn

Nhiều IDE và trình soạn thảo mã có sẵn hỗ trợ tích hợp cho `pytest` và các công cụ đảm bảo chất lượng mã khác.
Một số tuỳ chọn do cộng đồng đóng góp có thể được tìm thấy trên [trang công cụ lộ trình Python][Python track tools page].

[Pytest: Getting Started Guide]: https://docs.pytest.org/en/stable/getting-started.html
[Python track tools page]: https://exercism.org/docs/tracks/python/tools
[Python track tests page]: https://exercism.org/docs/tracks/python/tests
[pytest-cache]: https://pythonhosted.org/pytest-cache/
[pytest.ini]: https://github.com/exercism/python/blob/main/pytest.ini
[pytest: configuration file formats]: https://docs.pytest.org/en/stable/customize.html#configuration-file-formats
[pytest: marking test functions with attributes]: https://docs.pytest.org/en/stable/mark.html#raising-errors-on-unknown-marks
[pytest: working with custom markers]: https://docs.pytest.org/en/stable/example/markers.html#working-with-custom-markers
