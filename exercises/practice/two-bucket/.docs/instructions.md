# Hướng dẫn

Cho hai cái xô có kích thước khác nhau và biết xô nào cần đổ đầy trước, hãy xác định số hành động cần thiết để đong được chính xác số lít mong muốn bằng cách chuyển chất lỏng một cách có chiến lược giữa hai xô.

Có một số quy tắc mà lời giải của bạn phải tuân theo:

- Bạn chỉ có thể thực hiện một hành động tại một thời điểm.
- Chỉ có 3 hành động khả dĩ:
  1. Đổ từ xô này sang xô kia cho đến khi một trong hai điều xảy ra:
     a) xô thứ nhất cạn sạch
     b) xô thứ hai đầy
  2. Đổ hết nước trong một xô và không làm gì với xô còn lại.
  3. Đổ đầy một xô và không làm gì với xô còn lại.
- Sau một hành động, bạn không được rơi vào trạng thái mà xô bắt đầu ban đầu bị cạn sạch còn xô kia lại đầy.

Chương trình của bạn sẽ nhận đầu vào là:

- kích thước của xô thứ nhất
- kích thước của xô thứ hai
- số lít mong muốn cần đạt được
- xô nào cần đổ đầy trước, xô thứ nhất hoặc xô thứ hai

Chương trình của bạn cần xác định:

- tổng số hành động cần thực hiện để đạt được số lít mong muốn, bao gồm cả lần đổ đầy đầu tiên của xô bắt đầu
- xô nào cuối cùng sẽ chứa số lít mong muốn - xô thứ nhất hoặc xô thứ hai
- còn lại bao nhiêu lít trong xô còn lại

Lưu ý: bất kỳ khi nào có thay đổi ở một trong hai hoặc cả hai xô đều được tính là một (1) hành động.

Ví dụ:
Xô thứ nhất chứa được tối đa 7 lít, và xô thứ hai chứa được tối đa 11 lít.
Giả sử ở một bước nhất định, xô thứ nhất đang chứa 7 lít và xô thứ hai đang chứa 8 lít (7,8).
Nếu bạn đổ hết xô thứ nhất và không thay đổi xô thứ hai, để lại lần lượt 0 lít và 8 lít (0,8), thì đó được tính là một hành động.
Thay vào đó, nếu bạn đổ từ xô thứ nhất sang xô thứ hai cho đến khi xô thứ hai đầy, kết quả là 4 lít ở xô thứ nhất và 11 lít ở xô thứ hai (4,11), thì đó cũng chỉ được tính là một hành động.

Một ví dụ khác:
Xô thứ nhất chứa được 3 lít, và xô thứ hai chứa được tối đa 5 lít.
Bạn được yêu cầu bắt đầu với xô thứ nhất.
Vì vậy, hành động đầu tiên của bạn là đổ đầy xô thứ nhất.
Bạn chọn đổ hết xô thứ nhất cho hành động thứ hai.
Ở hành động thứ ba, bạn không được đổ đầy xô thứ hai, vì điều này vi phạm quy tắc thứ ba -- bạn không được kết thúc ở trạng thái sau bất kỳ hành động nào mà xô bắt đầu bị cạn sạch và xô kia lại đầy.

Được viết với <3 tại [Fullstack Academy][fullstack] bởi Lindsay Levine.

[fullstack]: https://www.fullstackacademy.com/
