# Hướng dẫn

Tạo một chuỗi domino.

Tìm cách sắp xếp một tập các quân domino cho trước sao cho chúng tạo thành một chuỗi domino hợp lệ.
Trong chuỗi, số chấm ở một nửa của quân này phải khớp với số chấm ở nửa kế cận của quân bên cạnh.
Ngoài ra, số chấm ở hai nửa không có quân kề bên (quân đầu tiên và quân cuối cùng) phải khớp với nhau.

Ví dụ với các quân `[2|1]`, `[2|3]` và `[1|3]`, bạn cần tính ra kết quả như `[1|2] [2|3] [3|1]` hoặc `[3|2] [2|1] [1|3]` hoặc `[1|3] [3|2] [2|1]`, v.v., sao cho số đầu và số cuối giống nhau.

Với các quân `[1|2]`, `[4|1]` và `[2|3]`, chuỗi thu được không hợp lệ: số đầu và số cuối của `[4|1] [1|2] [2|3]` không giống nhau.
4 != 3

Một số bộ kiểm thử có thể dùng các quân domino trùng nhau trong lời giải; hãy giả sử rằng nhiều bộ domino đang được sử dụng.
