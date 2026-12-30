# Phụ lục hướng dẫn

## Một vài gợi ý

Đối với hàm `filelike_objects_are_closed_on_exception`, tham số `filelike_object` sẽ là một thể hiện của lớp `FileLike` tuỳ chỉnh được định nghĩa trong bộ kiểm thử.
Lớp này triển khai các method sau:

- `open` và `close`, để mở và đóng tường minh.
- `__enter__` và `__exit__`, để mở và đóng ngầm định.
- `do_something`, có thể ném hoặc không ném ra một `Exception`.
