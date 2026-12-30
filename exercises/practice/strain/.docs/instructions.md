# Hướng dẫn

Hãy cài đặt phép toán `keep` và `discard` trên các tập hợp.
Cho một tập hợp và một vị từ trên các phần tử của tập hợp đó, `keep` trả về một tập hợp mới chứa các phần tử làm cho vị từ đúng, còn `discard` trả về một tập hợp mới chứa các phần tử làm cho vị từ sai.

Ví dụ, cho tập hợp các số:

- 1, 2, 3, 4, 5

Và vị từ:

- số đó có phải là số chẵn không?

Khi đó phép toán keep của bạn phải tạo ra:

- 2, 4

Còn phép toán discard phải tạo ra:

- 1, 3, 5

Lưu ý rằng hợp của keep và discard chính là toàn bộ các phần tử.

Các hàm có thể được đặt tên là `keep` và `discard`, hoặc có thể cần tên khác để không xung đột với các hàm hay khái niệm có sẵn trong ngôn ngữ của bạn.

## Ràng buộc

Đừng dùng các chức năng filter/reject/tương tự có sẵn trong thư viện chuẩn (*standard library*)!
Thay vào đó, hãy tự giải bài này bằng các công cụ cơ bản khác.
