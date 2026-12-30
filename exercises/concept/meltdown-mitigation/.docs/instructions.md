# Hướng dẫn

Trong bài tập này, chúng ta sẽ xây dựng một hệ thống điều khiển đơn giản cho lò phản ứng hạt nhân.

Để lò phản ứng tạo ra điện năng, nó phải ở trạng thái _tới hạn_ (*criticality*).
Nếu lò phản ứng ở trạng thái dưới tới hạn, nó có thể bị hư hại.
Nếu trạng thái lò phản ứng vượt quá tới hạn, nó có thể quá tải và dẫn đến nóng chảy lõi lò.
Chúng ta muốn giảm thiểu nguy cơ nóng chảy lõi lò và quản lý chính xác trạng thái của lò phản ứng.

Ba nhiệm vụ sau đây đều liên quan đến việc viết mã nhằm duy trì trạng thái lý tưởng cho lò phản ứng.

## 1. Kiểm tra tính tới hạn

Việc đầu tiên hệ thống điều khiển phải làm là kiểm tra xem lò phản ứng có đang _cân bằng tới hạn_ hay không.
Một lò phản ứng được gọi là cân bằng tới hạn nếu thoả mãn các điều kiện sau:

- Nhiệt độ nhỏ hơn 800 K.
- Số neutron phát ra mỗi giây lớn hơn 500.
- Tích của nhiệt độ và số neutron phát ra mỗi giây nhỏ hơn 500000.

Hãy triển khai hàm `is_criticality_balanced()` nhận `temperature` đo bằng kelvin và `neutrons_emitted` làm tham số (*parameter*), và trả về `True` nếu thoả mãn các điều kiện tới hạn, `False` nếu không.

```python
>>> is_criticality_balanced(750, 600)
True
```

## 2. Xác định dải công suất đầu ra

Khi lò phản ứng đã bắt đầu tạo ra điện năng, cần xác định hiệu suất của nó.
Hiệu suất được chia thành 4 mức:

1. `green` -> hiệu suất từ 80% trở lên,
2. `orange` -> hiệu suất dưới 80% nhưng ít nhất 60%,
3. `red` -> hiệu suất dưới 60% nhưng từ 30% trở lên,
4. `black` -> hiệu suất dưới 30%.

Giá trị phần trăm được tính theo công thức `(generated_power/theoretical_max_power)*100`
trong đó `generated_power` = `voltage` * `current`.
Lưu ý rằng giá trị phần trăm thường không phải số nguyên, vì vậy hãy cân nhắc dùng đúng các phép so sánh `<` và `<=`.

Hãy triển khai hàm `reactor_efficiency(<voltage>, <current>, <theoretical_max_power>)` với ba tham số: `voltage`, `current` và `theoretical_max_power`.
Hàm này cần trả về mức hiệu suất của lò phản ứng: 'green', 'orange', 'red' hoặc 'black'.

```python
>>> reactor_efficiency(200,50,15000)
'orange'
```

## 3. Cơ chế an toàn dự phòng

Nhiệm vụ cuối cùng của bạn là tạo ra một cơ chế an toàn dự phòng (*fail-safe*) nhằm tránh quá tải và nóng chảy lõi lò.
Cơ chế này sẽ xác định xem lò phản ứng đang ở dưới, bằng hay vượt quá ngưỡng tới hạn lý tưởng.
Sau đó tính tới hạn có thể được tăng, giảm hoặc dừng lại bằng cách đưa thanh điều khiển vào (hoặc rút ra khỏi) lò phản ứng.

Hãy triển khai hàm `fail_safe()` nhận 3 tham số: `temperature` đo bằng kelvin, `neutrons_produced_per_second` và `threshold`, rồi xuất ra mã trạng thái của lò phản ứng.

- Nếu `temperature * neutrons_produced_per_second` < 90% của `threshold`, xuất ra mã trạng thái 'LOW'
  cho biết cần rút thanh điều khiển ra để tạo thêm công suất.

- Nếu giá trị `temperature * neutrons_produced_per_second` nằm trong khoảng 10% quanh `threshold` (tức là thấp hơn ngưỡng từ 0-10%, bằng ngưỡng, hoặc cao hơn ngưỡng từ 0-10%), lò phản ứng đang ở trạng thái _tới hạn_ và cần xuất ra mã trạng thái 'NORMAL', cho biết lò phản ứng đang ở điều kiện tối ưu và thanh điều khiển đang ở vị trí lý tưởng.

- Nếu `temperature * neutrons_produced_per_second` không nằm trong các khoảng nêu trên, lò phản ứng đang đi vào trạng thái nóng chảy lõi lò và phải xuất ra mã trạng thái 'DANGER' để tắt lò phản ứng ngay lập tức.

```python
>>> fail_safe(temperature=1000, neutrons_produced_per_second=30, threshold=5000)
'DANGER'
```
