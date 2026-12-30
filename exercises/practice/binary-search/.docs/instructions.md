# Hướng dẫn

Nhiệm vụ của bạn là triển khai thuật toán tìm kiếm nhị phân (*binary search*).

Thuật toán tìm kiếm nhị phân tìm một phần tử trong `list` bằng cách liên tục chia đôi `list` đó, chỉ giữ lại nửa có chứa phần tử chúng ta đang tìm.
Nó cho phép chúng ta nhanh chóng thu hẹp các vị trí có thể của phần tử cho đến khi tìm thấy nó, hoặc cho đến khi chúng ta đã loại bỏ hết mọi vị trí có thể.

~~~~exercism/caution
Tìm kiếm nhị phân chỉ hoạt động khi một list đã được sắp xếp.
~~~~

Thuật toán diễn ra như sau:

- Tìm phần tử ở giữa của một `list` _đã sắp xếp_ và so sánh nó với phần tử chúng ta đang tìm.
- Nếu phần tử ở giữa chính là phần tử cần tìm, chúng ta đã hoàn thành!
- Nếu phần tử ở giữa lớn hơn phần tử cần tìm, chúng ta có thể loại bỏ phần tử đó và tất cả các phần tử **đứng sau** nó.
- Nếu phần tử ở giữa nhỏ hơn phần tử cần tìm, chúng ta có thể loại bỏ phần tử đó và tất cả các phần tử **đứng trước** nó.
- Nếu mọi phần tử của `list` đều đã bị loại bỏ thì phần tử cần tìm không có trong `list`.
- Nếu không, lặp lại quy trình trên phần chưa bị loại bỏ của `list`.

Dưới đây là một ví dụ:

Giả sử chúng ta đang tìm số 23 trong `list` đã sắp xếp sau: `[4, 8, 12, 16, 23, 28, 32]`.

- Chúng ta bắt đầu bằng cách so sánh 23 với phần tử ở giữa, 16.
- Vì 23 lớn hơn 16, chúng ta có thể loại bỏ nửa bên trái của `list`, chỉ còn lại `[23, 28, 32]`.
- Sau đó chúng ta so sánh 23 với phần tử ở giữa mới, 28.
- Vì 23 nhỏ hơn 28, chúng ta có thể loại bỏ nửa bên phải của `list`: `[23]`.
- Chúng ta đã tìm thấy phần tử của mình.
