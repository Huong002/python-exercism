<a id="instructions"></a>
# Hướng dẫn

Viết chương trình mô phỏng robot.

Cơ sở thử nghiệm của một nhà máy robot cần chương trình để xác minh chuyển động của robot.

Các robot có ba chuyển động khả dĩ:

- rẽ phải
- rẽ trái
- tiến lên

Robot được đặt trên một lưới vô hạn giả định, hướng về một phía cụ thể (bắc, đông, nam, hoặc tây) tại một tập toạ độ {x,y}, ví dụ {3,8}, với toạ độ tăng dần về phía bắc và phía đông.

Sau đó, robot nhận một loạt chỉ dẫn; tại thời điểm đó, cơ sở thử nghiệm sẽ xác minh vị trí mới của robot và hướng mà nó đang quay mặt tới.

- Chuỗi chữ cái "RAALAL" có nghĩa là:
  - Rẽ phải
  - Tiến lên hai lần
  - Rẽ trái
  - Tiến lên một lần
  - Rẽ trái thêm một lần nữa
- Giả sử một robot xuất phát tại {7, 3} hướng về phía bắc.
  Khi chạy chuỗi chỉ dẫn này, nó sẽ dừng ở {9, 4} hướng về phía tây.
