# Hướng dẫn

Triển khai phép toán `accumulate`: nhận vào một tập hợp và một phép toán để thực hiện trên từng phần tử của tập hợp đó, rồi trả về một tập hợp mới chứa kết quả sau khi áp dụng phép toán lên từng phần tử của tập hợp đầu vào.

Cho tập hợp các số:

- 1, 2, 3, 4, 5

Và phép toán:

- bình phương một số (`x => x * x`)

Mã nguồn của bạn cần tạo ra được tập hợp các số bình phương:

- 1, 4, 9, 16, 25

Hãy xem bộ test để biết chữ ký hàm mong đợi.

## Giới hạn

Đừng dùng các chức năng collect/map/fmap hay tương tự do thư viện chuẩn (*standard library*) cung cấp!
Thay vào đó, hãy tự giải bài này bằng các công cụ cơ bản khác.
