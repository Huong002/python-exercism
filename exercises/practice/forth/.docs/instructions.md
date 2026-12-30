# Hướng dẫn

Hãy cài đặt một bộ đánh giá (evaluator) cho một tập con rất đơn giản của Forth.

[Forth][forth] là một ngôn ngữ lập trình dựa trên stack.
Hãy cài đặt một bộ đánh giá rất cơ bản cho một tập con nhỏ của Forth.

Bộ đánh giá của bạn phải hỗ trợ các từ (word) sau:

- `+`, `-`, `*`, `/` (số học số nguyên)
- `DUP`, `DROP`, `SWAP`, `OVER` (thao tác với stack)

Bộ đánh giá của bạn cũng phải hỗ trợ định nghĩa các từ mới bằng cú pháp thông thường: `: word-name definition ;`.

Để đơn giản, kiểu dữ liệu (*data type*) duy nhất bạn cần hỗ trợ là số nguyên có dấu kích thước ít nhất 16 bit.

Bạn nên dùng các quy tắc cú pháp sau: một số là một dãy gồm một hoặc nhiều chữ số (ASCII), còn một từ là một dãy gồm một hoặc nhiều chữ cái, chữ số, ký hiệu hoặc dấu câu không phải là số.
(Forth có thể dùng các quy tắc hơi khác, nhưng như vậy là đủ gần đúng.)

Các từ không phân biệt chữ hoa chữ thường.

[forth]: https://en.wikipedia.org/wiki/Forth_%28programming_language%29
