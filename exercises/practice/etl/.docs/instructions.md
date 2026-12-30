<a id="instructions"></a>
# Hướng dẫn

Nhiệm vụ của bạn là thay đổi định dạng dữ liệu của các chữ cái và điểm số tương ứng trong trò chơi.

Hiện tại, các chữ cái được lưu theo nhóm dựa trên điểm số, theo ánh xạ một-nhiều (*one-to-many mapping*).

- 1 điểm: "A", "E", "I", "O", "U", "L", "N", "R", "S", "T",
- 2 điểm: "D", "G",
- 3 điểm: "B", "C", "M", "P",
- 4 điểm: "F", "H", "V", "W", "Y",
- 5 điểm: "K",
- 8 điểm: "J", "X",
- 10 điểm: "Q", "Z",

Cần thay đổi cấu trúc này để lưu từng chữ cái riêng lẻ kèm điểm số của nó theo ánh xạ một-một (*one-to-one mapping*).

- "a" đáng giá 1 điểm.
- "b" đáng giá 3 điểm.
- "c" đáng giá 3 điểm.
- "d" đáng giá 2 điểm.
- v.v.

Là một phần của thay đổi này, nhóm cũng quyết định chuyển các chữ cái sang chữ thường thay vì chữ hoa.

~~~~exercism/note
Nếu bạn muốn xem dữ liệu trước đây có cấu trúc như thế nào và cần thay đổi ra sao, hãy xem các ví dụ trong bộ test.
~~~~
