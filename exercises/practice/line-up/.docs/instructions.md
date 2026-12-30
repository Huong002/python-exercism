# Hướng dẫn

Cho một cái tên và một con số, nhiệm vụ của bạn là tạo ra một câu sử dụng cái tên đó và con số đó dưới dạng [số thứ tự][ordinal-numeral].
Yaʻqūb dự kiến sử dụng các số từ 1 đến 999.

Quy tắc:

- Các số kết thúc bằng 1 (trừ các số kết thúc bằng 11) → `"st"`
- Các số kết thúc bằng 2 (trừ các số kết thúc bằng 12) → `"nd"`
- Các số kết thúc bằng 3 (trừ các số kết thúc bằng 13) → `"rd"`
- Tất cả các số khác → `"th"`

Ví dụ:

- `"Mary", 1` → `"Mary, you are the 1st customer we serve today. Thank you!"`
- `"John", 12` → `"John, you are the 12th customer we serve today. Thank you!"`
- `"Dahir", 162` → `"Dahir, you are the 162nd customer we serve today. Thank you!"`

[ordinal-numeral]: https://en.wikipedia.org/wiki/Ordinal_numeral
