# Hướng dẫn

Phân tích cú pháp (*parse*) một chuỗi Smart Game Format.

[SGF][sgf] là một định dạng chuẩn dùng để lưu trữ tệp trò chơi bàn cờ, đặc biệt là cờ vây.

SGF là một định dạng khá đơn giản.
Một tệp SGF thường chứa một cây duy nhất gồm các nút, trong đó mỗi nút là một danh sách thuộc tính.
Danh sách thuộc tính chứa các cặp khoá-giá trị; mỗi khoá chỉ có thể xuất hiện một lần nhưng có thể có nhiều giá trị.

Bài tập này yêu cầu bạn phân tích cú pháp một chuỗi SGF và trả về một cấu trúc cây gồm các thuộc tính.

Một tệp SGF có thể trông như thế này:

```text
(;FF[4]C[root]SZ[19];B[aa];W[ab])
```

Đây là một cây có ba nút:

- Nút gốc ở cấp cao nhất có ba thuộc tính: FF\[4\] (khoá = "FF", giá trị = "4"), C\[root\] (khoá = "C", giá trị = "root") và SZ\[19\] (khoá = "SZ", giá trị = "19").
  (FF chỉ phiên bản SGF, C là bình luận và SZ là kích thước bàn cờ.)
  - Nút gốc có một nút con duy nhất chứa một thuộc tính duy nhất: B\[aa\].
    (Quân Đen đi vào điểm được mã hoá là "aa", tức là điểm 1-1.)
    - Nút B\[aa\] có một nút con duy nhất chứa một thuộc tính duy nhất: W\[ab\].

Như bạn có thể hình dung, một tệp SGF chứa rất nhiều nút chỉ có một nút con, đó là lý do có cách viết tắt cho trường hợp này.

SGF có thể mã hoá các biến thể của nước đi.
Người chơi cờ vây thường quay lui rất nhiều khi xem lại ván cờ (hãy thử nước này, không hiệu quả, thử nước kia) và SGF hỗ trợ các biến thể của chuỗi nước đi.
Ví dụ:

```text
(;FF[4](;B[aa];W[ab])(;B[dd];W[ee]))
```

Ở đây, nút gốc có hai biến thể.
Biến thể đầu tiên (theo quy ước chỉ nước đi thực tế đã được chơi) là nơi quân Đen đi vào 1-1.
Quân Đen được thầy gửi tệp này và chỉ ra một nước đi hợp lý hơn ở nút con thứ hai của nút gốc: `B[dd]` (điểm 4-4, một khai cuộc rất chuẩn để chiếm góc).

Một khoá có thể có nhiều giá trị đi kèm.
Ví dụ:

```text
(;FF[4];AB[aa][ab][ba])
```

Ở đây `AB` (add black - thêm quân đen) được dùng để thêm ba quân đen lên bàn cờ.

Tất cả giá trị thuộc tính sẽ có [kiểu Text của SGF][sgf-text].
Bạn không cần cài đặt bất kỳ kiểu giá trị nào khác.
Mặc dù bạn có thể đọc [tài liệu đầy đủ về kiểu Text][sgf-text], dưới đây là bản tóm tắt các điểm quan trọng:

- Ký tự xuống dòng sẽ bị xoá nếu nó đứng ngay sau `\`, nếu không chúng vẫn giữ nguyên là ký tự xuống dòng.
- Tất cả ký tự khoảng trắng khác ngoài xuống dòng đều được chuyển thành dấu cách.
- `\` là ký tự thoát (*escape character*).
  Bất kỳ ký tự không phải khoảng trắng nào sau `\` đều được giữ nguyên.
  Bất kỳ ký tự khoảng trắng nào sau `\` đều tuân theo các quy tắc trên.
  Lưu ý rằng SGF **không** có chuỗi thoát cho các ký tự khoảng trắng như `\t` hay `\n`.

Hãy cẩn thận để không nhầm lẫn giữa:

- Chuỗi như được biểu diễn trong chuỗi literal (*string literal*) trong các bài kiểm thử
- Chuỗi được truyền vào bộ phân tích cú pháp SGF

Các chuỗi thoát trong chuỗi literal có thể đã được bộ phân tích cú pháp của ngôn ngữ lập trình xử lý trước khi chúng được truyền vào bộ phân tích cú pháp SGF.

Vẫn còn vài điểm phức tạp khác trong SGF (và trong việc phân tích cú pháp nói chung), nhưng bạn có thể bỏ qua phần lớn chúng.
Bạn nên giả định rằng đầu vào được mã hoá theo UTF-8; các bài kiểm thử sẽ không chứa thuộc tính bảng mã (*charset*), nên đừng lo lắng về điều đó.
Hơn nữa, bạn có thể giả định rằng tất cả ký tự xuống dòng đều theo kiểu Unix (`\n`, không có `\r` hay `\r\n` trong bài kiểm thử) và không có khoảng trắng tuỳ chọn giữa các thuộc tính, nút, v.v. trong các bài kiểm thử.

[sgf]: https://en.wikipedia.org/wiki/Smart_Game_Format
[sgf-text]: https://www.red-bean.com/sgf/sgf4.html#text
