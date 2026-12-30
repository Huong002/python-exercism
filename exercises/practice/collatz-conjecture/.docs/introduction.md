# Giới thiệu

Một buổi tối nọ, bạn tình cờ bắt gặp một cuốn sổ cũ đầy những dòng chữ ngoằn ngoèo khó hiểu, như thể ai đó đã miệt mài theo đuổi một ý tưởng nào đó.
Trên một trang giấy, một câu hỏi duy nhất nổi bật lên: **Liệu mọi con số đều có thể tìm được đường về 1 không?**
Nó gắn liền với thứ gọi là **Giả thuyết Collatz**, một bài toán đã làm bối rối giới tư duy suốt hàng thập kỷ.

Các quy tắc tưởng chừng rất đơn giản.
Hãy chọn bất kỳ số nguyên dương nào.

- Nếu là số chẵn, chia cho 2.
- Nếu là số lẻ, nhân với 3 rồi cộng thêm 1.

Sau đó, lặp lại các bước này với kết quả vừa có và cứ tiếp tục mãi như vậy.

Tò mò, bạn chọn số 12 để thử nghiệm và bắt đầu hành trình:

12 ➜ 6 ➜ 3 ➜ 10 ➜ 5 ➜ 16 ➜ 8 ➜ 4 ➜ 2 ➜ 1

Tính từ số thứ hai (6), mất 9 bước để đạt tới 1, và mỗi lần lặp lại quy tắc, con số lại thay đổi.
Ban đầu, dãy số có vẻ khó đoán — nhảy lên, nhảy xuống đủ kiểu.
Thế nhưng, giả thuyết này khẳng định rằng dù bắt đầu từ số nào, chúng ta cũng sẽ luôn dừng lại ở 1.

Điều đó thật hấp dẫn, nhưng cũng đầy bí ẩn.
Tại sao cách này dường như lúc nào cũng đúng?
Liệu có tồn tại một con số khiến quá trình bị phá vỡ, lặp vô hạn hoặc chạy ra tới vô cùng không?
Cuốn sổ gợi ý rằng giải được bài toán này có thể hé lộ một điều sâu sắc — và cùng với đó, danh vọng, [tiền thưởng][collatz-prize], và một vị trí trong lịch sử đang chờ đợi bất kỳ ai mở khoá được bí mật của nó.

[collatz-prize]: https://mathprize.net/posts/collatz-conjecture/
