# Hướng dẫn

Hãy tính khoảng cách Hamming giữa hai chuỗi DNA.

Đột biến đơn giản là một sai sót xảy ra trong quá trình tạo hoặc sao chép axit nucleic, đặc biệt là DNA.
Vì axit nucleic đóng vai trò thiết yếu đối với các chức năng của tế bào, đột biến thường gây ra hiệu ứng dây chuyền trong toàn bộ tế bào.
Mặc dù về mặt kỹ thuật đột biến là sai sót, một đột biến cực kỳ hiếm có thể trang bị cho tế bào một thuộc tính có lợi.
Trên thực tế, các tác động vĩ mô của quá trình tiến hoá bắt nguồn từ kết quả tích luỹ của những đột biến vi mô có lợi qua nhiều thế hệ.

Loại đột biến axit nucleic đơn giản và phổ biến nhất là đột biến điểm, thay thế một bazơ này bằng một bazơ khác tại một nuclêôtit duy nhất.

Bằng cách đếm số lượng khác biệt giữa hai chuỗi DNA tương đồng được lấy từ các hệ gen khác nhau có chung tổ tiên, chúng ta có được thước đo số lượng đột biến điểm tối thiểu có thể đã xảy ra trên con đường tiến hoá giữa hai chuỗi.

Con số này được gọi là 'khoảng cách Hamming'

    GAGCCTACTAACGGGAT
    CATCGTAATGACGGCCT
    ^ ^ ^  ^ ^    ^^

Khoảng cách Hamming giữa hai chuỗi DNA này là 7.

## Ghi chú triển khai

Khoảng cách Hamming chỉ được định nghĩa cho các chuỗi có cùng độ dài.
Do đó bạn có thể giả định rằng chỉ những chuỗi có cùng độ dài mới được truyền vào hàm tính khoảng cách Hamming của bạn.

**Lưu ý: Bài toán này đã lỗi thời và được thay thế bằng bài toán có tên `hamming`.**
