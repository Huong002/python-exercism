# Biểu diễn mã nguồn

[Python representer][representer] xử lý và chuẩn hoá lời giải của học viên về một dạng "tổng quát" hơn:

- Mã nguồn được chuyển đổi thành cây cú pháp trừu tượng (*AST*) bằng cách dùng [module AST của Python][python-ast].
- AST cuối cùng được chuyển thành một chuỗi không có khoảng trắng hay thụt lề (*indentation*), và xuất ra tệp `representation.txt`.
- Để phục vụ việc xử lý sự cố, `representation.out` chứa AST ban đầu, AST đã chỉnh sửa, và bản biểu diễn mã nguồn đã áp dụng các bước chuẩn hoá.

- Các phần bị loại bỏ:
  - `type hints` (_bao gồm cả `type hints` trong dataclass, xem mục Chuẩn hoá bên dưới_)
  - các lời gọi `print()`
  - các khối `if __name__ == "__main__"`
  - các chú thích (*comments*)
  - các `docstring`

- Các phần được thay thế:
  - tên do người dùng định nghĩa được thay bằng giá trị giữ chỗ (*placeholders*) (_bao gồm tên hàm, tham số và biến trong `lambda`_)

- Các bước chuẩn hoá:
  - dấu nháy chuỗi `'` được đổi thành `"` (_dấu ngoặc kép_), trừ khi cần dùng ký tự thoát thì chúng được giữ nguyên.
  - các literal số được xoá toàn bộ dấu gạch dưới và ký hiệu khoa học được tính theo vị trí:
    - **66_777_888_433** được chuyển thành 66777888433
    - **1_999_878_473.66** được chuyển thành 1999878473.66
    - **77_555_998_125.445_779** được chuyển thành 77555998125.44579
    - **44_573_123.445_312+123_674.889_12j** được chuyển thành 44573123.445312 + 123674.88912j
    - **1e6** được chuyển thành 1000000.0 # <-- 1000000
    - **1e2+.23** được chuyển thành 100.0 + 0.23 # <-- 100.23
    - **1e2+1_23e0+4.4e-1** được chuyển thành 100.0 + 123.0 + 0.44 # <-- 223.44
    - **7e6+7e5+5e4+9.98e2+4.45_779e-1** được chuyển thành 7000000.0 + 700000.0 + 50000.0 + 998.0 + 0.445779 # <-- 7750998.445779
    - **(7e6+7e5+5e4+9.98e1+4.457_79e-1)+(1e2+1.23e1+4.444_23e-1)*1*j** được chuyển thành (7000000.0 + 700000.0 + 50000.0 + 99.8 + 0.445779 + (100.0 + 12.3 + 0.444423) * 1j)  # <-- 7750100.245779+112.744423j
  - các hàm và lớp có phần thân rỗng sau khi loại bỏ `docstring` sẽ được gán `pass` vào phần thân.
  - các dataclass có thành viên dữ liệu được chú thích kiểu nhưng chưa gán giá trị sẽ được gán giá trị `None`.
  - Xem `docstring` bắt đầu từ [dòng 153 của `normalizer.py`][normalizer-py-docstring] để biết thêm chi tiết.

[representer]: https://github.com/exercism/python-representer/tree/main/representer
[normalizer-py-docstring]: https://github.com/exercism/python-representer/blob/fbdf9e30c3e8298accd63e4758c4d895a2f29f3a/representer/normalizer.py#L153
[python-ast]: https://docs.python.org/3/library/ast.html#module-ast
