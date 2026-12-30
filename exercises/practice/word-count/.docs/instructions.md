# Hướng dẫn

Nhiệm vụ của bạn là đếm xem mỗi từ xuất hiện bao nhiêu lần trong phụ đề của một bộ phim truyền hình.

Phụ đề từ những bộ phim này chỉ sử dụng các ký tự ASCII.

Các nhân vật thường nói chuyện bằng tiếng Anh đời thường, sử dụng các dạng rút gọn như _they're_ hoặc _it's_.
Mặc dù các dạng rút gọn này đến từ hai từ (ví dụ _we are_), dạng rút gọn (_we're_) được coi là một từ duy nhất.

Các từ có thể được phân tách bằng bất kỳ dạng dấu câu nào (ví dụ ":", "!", hoặc "?") hoặc khoảng trắng (ví dụ "\t", "\n", hoặc " ").
Dấu câu duy nhất không phân tách các từ là dấu nháy đơn trong các dạng rút gọn.

Các con số được coi là từ.
Nếu phụ đề ghi _It costs 100 dollars._ thì _100_ sẽ là một từ riêng biệt.

Các từ không phân biệt chữ hoa chữ thường.
Ví dụ, từ _you_ xuất hiện ba lần trong câu sau:

> You come back, you hear me? DO YOU HEAR ME?

Thứ tự của số lần đếm từ trong kết quả không quan trọng.

Dưới đây là một ví dụ kết hợp nhiều yếu tố đã thảo luận ở trên:

- từ đơn
- dạng rút gọn
- số
- từ không phân biệt chữ hoa chữ thường
- dấu câu (bao gồm cả dấu nháy đơn) để phân tách từ
- các dạng khoảng trắng khác nhau để phân tách từ

`"That's the password: 'PASSWORD 123'!", cried the Special Agent.\nSo I fled.`

Ánh xạ cho phụ đề này sẽ là:

```text
123: 1
agent: 1
cried: 1
fled: 1
i: 1
password: 2
so: 1
special: 1
that's: 1
the: 2
```
