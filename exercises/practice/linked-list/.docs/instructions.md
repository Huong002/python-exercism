# Hướng dẫn

Nhóm của bạn đã quyết định sử dụng danh sách liên kết đôi (*doubly linked list*) để biểu diễn mỗi tuyến tàu trong lịch trình.
Mỗi ga dọc theo tuyến tàu sẽ được biểu diễn bằng một nút (*node*) trong danh sách liên kết.

Bạn không cần lo lắng về thời gian đến và đi tại các ga.
Mỗi ga sẽ đơn giản được biểu diễn bằng một con số.

Các tuyến tàu có thể được mở rộng bằng cách thêm ga vào đầu hoặc cuối tuyến.
Chúng cũng có thể được rút ngắn bằng cách xoá bớt ga ở đầu hoặc cuối tuyến.

Đôi khi một ga bị đóng cửa, và trong trường hợp đó ga cần được xoá khỏi tuyến, ngay cả khi nó không nằm ở đầu hay cuối tuyến.

Kích thước của một tuyến được đo không phải bằng quãng đường tàu chạy, mà bằng số lượng ga mà tàu dừng lại.

~~~~exercism/note
Danh sách liên kết (*linked list*) là một cấu trúc dữ liệu nền tảng trong khoa học máy tính, thường được dùng để cài đặt các cấu trúc dữ liệu khác.
Như tên gọi của nó, đây là một danh sách gồm các nút được liên kết với nhau.
Đó là một danh sách các "nút", trong đó mỗi nút liên kết với nút lân cận hoặc các nút lân cận của nó.
Trong một **danh sách liên kết đơn**, mỗi nút chỉ liên kết với nút theo sau nó.
Trong một **danh sách liên kết đôi**, mỗi nút liên kết với cả nút đứng trước lẫn nút đứng sau nó.

Nếu bạn muốn tìm hiểu sâu hơn về danh sách liên kết, hãy xem [bài viết này][intro-linked-list] với các hình vẽ minh hoạ rất dễ hiểu.

[intro-linked-list]: https://medium.com/basecs/whats-a-linked-list-anyway-part-1-d8b7e6508b9d
~~~~
