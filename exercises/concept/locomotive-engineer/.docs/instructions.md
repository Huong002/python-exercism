# Hướng dẫn

Người bạn Linus của bạn là một kỹ sư đầu máy xe lửa chuyên lái tàu chở hàng giữa các thành phố.
Mặc dù Linus rất giỏi điều khiển tàu, họ lại không giỏi xử lý công tác hậu cần hay máy tính.
Họ muốn nhờ bạn lập trình giúp để sắp xếp thông tin đoàn tàu và sửa các lỗi trong dữ liệu tuyến đường.

~~~~exercism/note
Bài tập này có thể dễ dàng giải bằng slicing, indexing, và các method khác nhau của `dict`.
Tuy nhiên, chúng tôi muốn bạn luyện tập packing, unpacking, và gán nhiều biến cùng lúc khi giải từng nhiệm vụ bên dưới.
~~~~

## 1. Tạo danh sách tất cả các toa tàu

Người bạn của bạn đã theo dõi mã định danh (ID) của từng toa tàu, nhưng họ không bao giờ chắc chắn hệ thống sẽ phải xử lý bao nhiêu toa tại một thời điểm.
Phần còn lại của chương trình hậu cần sẽ dễ làm việc hơn nhiều nếu dữ liệu này được gom vào một `list` thống nhất.

Hãy cài đặt hàm `get_list_of_wagons()` nhận số lượng ID toa tàu tuỳ ý.
Mỗi ID sẽ là một số nguyên dương.
Sau đó hàm cần `return` các ID đã cho dưới dạng một `list` duy nhất.

```python
>>> get_list_of_wagons(1, 7, 12, 3, 14, 8, 5)
[1, 7, 12, 3, 14, 8, 5]
```

## 2. Sửa danh sách toa tàu

Đến đây, bạn đã bắt đầu nắm được cấu trúc dữ liệu và cách nó được dùng trong chương trình hậu cần.
Hệ thống ID luôn gán ID **1** cho đầu máy, còn các toa còn lại trong đoàn tàu nhận một ID ngẫu nhiên lớn hơn **1**.

Người bạn của bạn phải nối thêm hai toa mới vào tàu và quên cập nhật hệ thống!
Hiện tại, đầu máy (ID 1) đang nằm ở vị trí _thứ ba_ trong `list`.
Hai toa mới phải được chuyển xuống cuối `list`, nếu không mọi thứ sẽ bị sai thứ tự.


Mọi chuyện còn phức tạp hơn khi người bạn của bạn vừa phát hiện một `list` thứ hai dường như chứa các ID toa tàu bị thiếu.
Tất cả những gì họ nhớ được là sau khi hai toa mới được chuyển xuống cuối, các ID từ `list` thứ hai này phải được đặt ngay phía sau đầu máy.

Linus sẽ rất biết ơn bạn vì đã sửa lỗi và hợp nhất dữ liệu giúp họ.

Hãy cài đặt hàm `fix_list_of_wagons()` nhận hai `lists` chứa các ID toa tàu.
Hàm cần chuyển hai phần tử đầu tiên của `list` thứ nhất xuống cuối, và chèn các giá trị từ `list` thứ hai ngay phía sau (_bên phải_) ID đầu máy (**1**).
Sau đó hàm cần `return` một `list` đã được chỉnh sửa.

```python
>>> fix_list_of_wagons([2, 5, 1, 7, 4, 12, 6, 3, 13], [3, 17, 6, 15])
[1, 3, 17, 6, 15, 7, 4, 12, 6, 3, 13, 2, 5]
```

## 3. Thêm các điểm dừng còn thiếu

Giờ mọi dữ liệu toa tàu đã chính xác, Linus muốn bạn cập nhật thông tin tuyến đường trong hệ thống.
Trên một tuyến vận chuyển, đoàn tàu có thể dừng tại một vài ga khác nhau để lấy và/hoặc giao hàng.
Mỗi chuyến đi có thể có số lượng điểm giao nhận trung gian khác nhau.
Người bạn của bạn muốn bạn cập nhật `dict` tuyến đường của hệ thống với mọi thông tin giao nhận còn thiếu hoặc bổ sung.

Hãy cài đặt hàm `add_missing_stops()` nhận một `dict` tuyến đường theo sau bởi số lượng đối số (*argument*) từ khoá tuỳ ý.
Các đối số này có thể ở dạng một `dict` chứa một hoặc nhiều điểm dừng, hoặc bất kỳ số lượng cặp từ khoá `stop_number=city` nào.
Sau đó hàm của bạn cần trả về `dict` tuyến đường đã cập nhật với một `key` mới chứa `list` tất cả các điểm dừng được thêm vào theo đúng thứ tự.

```python
>>> add_missing_stops({"from": "New York", "to": "Miami"},
                      stop_1="Washington, DC", stop_2="Charlotte", stop_3="Atlanta",
                      stop_4="Jacksonville", stop_5="Orlando")

{"from": "New York", "to": "Miami", "stops": ["Washington, DC", "Charlotte", "Atlanta", "Jacksonville", "Orlando"]}
```

## 4. Mở rộng thông tin tuyến đường

Linus đang làm việc với chương trình định tuyến và nhận thấy một số tuyến bị thiếu thông tin quan trọng.
Thông tin tuyến ban đầu đã được tạo dưới dạng một `dict` và người bạn của bạn muốn bạn cập nhật `dict` đó với mọi thông tin còn thiếu.
Mỗi tuyến trong hệ thống đòi hỏi các chi tiết hơi khác nhau, vì vậy Linus thực sự muốn có một giải pháp tổng quát.

Hãy cài đặt hàm `extend_route_information()` nhận hai `dicts`.
`dict` thứ nhất chứa thành phố xuất phát và thành phố đích mà tuyến tàu chạy qua.

`dict` thứ hai chứa các thông tin tuyến khác như tốc độ tàu, chiều dài, hoặc nhiệt độ.
Hàm cần trả về một `dict` tổng hợp chứa toàn bộ thông tin tuyến đường.

~~~~exercism/note
`dict` thứ hai có thể chứa các thuộc tính khác hoặc nhiều hơn so với các thuộc tính hiển thị trong ví dụ.
~~~~

```python
>>> extend_route_information({"from": "Berlin", "to": "Hamburg"}, {"length": "100", "speed": "50"})
{"from": "Berlin", "to": "Hamburg", "length": "100", "speed": "50"}
```

## 5. Sửa bãi tập kết toa tàu

Khi khảo sát bãi tập kết toa tàu, Linus nhận thấy các toa không được sắp xếp theo đúng thứ tự.
Ngoài ID, mỗi toa còn có một màu sắc tương ứng với loại hàng hoá mà nó chở.
Các toa được lưu trong bãi theo dạng lưới, trong đó mỗi cột gồm các toa có cùng màu.

Tuy nhiên, hệ thống hậu cần lại hiển thị các `lists` toa tàu cần lưu kho với các _hàng_ được nhóm theo màu.
Để lưới lưu kho hoạt động chính xác, mỗi _hàng_ phải có ba màu khác nhau sao cho các _cột_ thẳng hàng theo màu.
Người bạn của bạn muốn bạn sắp xếp lại các `lists` của bãi tập kết để các toa được lưu trữ đúng vị trí.

Hãy cài đặt hàm `fix_wagon_depot()` nhận một `list` gồm ba phần tử.
Mỗi phần tử trong `list` là một danh sách con (hoặc "hàng") chứa ba `tuples`.
Mỗi `tuple` là một cặp `(<wagon ID>, <wagon color>)`.

Hàm của bạn cần trả về một `list` với ba `lists` "hàng" đã được sắp xếp lại sao cho các toa được hoán đổi về đúng vị trí.

```python
>>> fix_wagon_depot([
                    [(2, "red"), (4, "red"), (8, "red")],
                    [(5, "blue"), (9, "blue"), (13,"blue")],
                    [(3, "orange"), (7, "orange"), (11, "orange")],
                    ])

[
[(2, "red"), (5, "blue"), (3, "orange")],
[(4, "red"), (9, "blue"), (7, "orange")],
[(8, "red"), (13,"blue"), (11, "orange")]
]
```
