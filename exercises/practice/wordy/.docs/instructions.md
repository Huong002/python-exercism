# Hướng dẫn

Phân tích cú pháp và tính toán các bài toán đố đơn giản, trả về đáp án là một số nguyên.

## Vòng lặp 0 — Số

Những bài toán không có phép tính nào đơn giản chỉ trả về chính con số được cho.

> What is 5?

Kết quả là 5.

## Vòng lặp 1 — Phép cộng

Cộng hai số lại với nhau.

> What is 5 plus 13?

Kết quả là 18.

Hãy xử lý cả số lớn và số âm.

## Vòng lặp 2 — Phép trừ, phép nhân và phép chia

Bây giờ, thực hiện ba phép tính còn lại.

> What is 7 minus 5?

2

> What is 6 multiplied by 4?

24

> What is 25 divided by 5?

5

## Vòng lặp 3 — Nhiều phép tính

Xử lý một chuỗi phép tính theo đúng thứ tự.

Vì đây là các bài toán đố bằng lời, hãy tính biểu thức (*expression*) từ trái sang phải, _bỏ qua thứ tự ưu tiên phép tính thông thường._

> What is 5 plus 13 plus 6?

24

> What is 3 plus 2 multiplied by 3?

15 (tức là không phải 9)

## Vòng lặp 4 — Lỗi

Bộ phân tích cú pháp nên từ chối:

- Các phép toán không được hỗ trợ ("What is 52 cubed?")
- Các câu hỏi không phải toán học ("Who is the President of the United States")
- Các bài toán đố có cú pháp không hợp lệ ("What is 1 plus plus 2?")
