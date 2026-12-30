# Hướng dẫn

Công ty nơi bạn làm việc muốn giảm lượng khí thải carbon, vì vậy họ nhờ bạn viết một chương trình để tính mức tiêu thụ điện và chi phí vận hành các thiết bị điện tử.

## 1. Tính số giờ dư

Sếp của bạn có một chương trình tính thời gian chạy của các thiết bị điện tử khác nhau.
Hiện tại, thời gian được lưu theo giờ.
Khi cộng các giờ lại, sếp bạn nhận thấy khoảng thời gian không chính xác.
Họ muốn bạn cộng thêm 3 giờ nữa vào dữ liệu thời gian.
Họ cũng muốn biết có bao nhiêu giờ "dư" sau khi quy đổi dữ liệu sang các ngày "trọn vẹn" (một ngày có 24 giờ).
Thời gian cần quy đổi có thể không phải là số ngày chẵn.

Hãy cài đặt hàm `get_extra_hours()` nhận vào một số nguyên lưu số giờ.
Hàm cần thực hiện điều chỉnh "giờ dư" phù hợp, rồi `return` một số nguyên biểu diễn số giờ cần trừ bớt khỏi tổng số để được thời gian tính bằng các ngày "trọn vẹn".

```python
>>> get_extra_hours(25)
4
```

## 2. Tính giá trị kW

Sếp của bạn muốn biết mức tiêu thụ điện của các thiết bị điện tử theo đơn vị kW.
kW là viết tắt của kilowatt, trong đó watt là đơn vị công suất.
Tiền tố kilo trong hệ mét có nghĩa là 1.000.
Một kilowatt == 1.000 watt.

Hãy cài đặt hàm `get_kW_value()` nhận vào một số nguyên lưu số watt.
Sau đó hàm cần `return` số watt dưới dạng kilowatt, làm tròn đến 1 chữ số thập phân.

```python
>>> get_kW_value(1150)
1.2
```

## 3. Tính giá trị kWh

Để có thể tính chi phí vận hành các thiết bị điện tử, sếp bạn cần biết mức tiêu thụ điện theo đơn vị kWh.
kWh là viết tắt của kilowatt-giờ, trong đó giờ là đơn vị thời gian.
Một kilowatt-giờ == 1.000 watt sử dụng trong 1 giờ.
Một giờ gồm 60 phút và một phút gồm 60 giây.
Một giờ bằng 3.600 giây.
Để tính giá trị kWh, bạn phải đổi watt sang kW, rồi chia lấy phần nguyên (floor-divide) kết quả cho 3.600.

Hãy cài đặt hàm `get_kWh_value()` nhận vào một số nguyên lưu số watt.
Sau đó hàm cần `return` số kilowatt-giờ dưới dạng một số nguyên.

```python
>>> get_kWh_value(5000000)
1
```

## 4. Tính hiệu suất

Các thiết bị điện tử không đạt hiệu suất 100%.
Do đó, sếp bạn muốn bạn tính _hiệu suất_ của thiết bị điện tử.
Để tính hiệu suất, bạn phải chia hệ số công suất (_một số `float` từ 0 đến 100_) cho 100.

Hãy cài đặt hàm `get_efficiency()` nhận vào một `float` lưu hệ số công suất.
Sau đó hàm cần `return` hiệu suất đã tính dưới dạng `float`.

```python
>>> get_efficiency(80)
0.8
```

## 5. Tính chi phí

Sếp bạn muốn biết chi phí vận hành các thiết bị điện tử.
Chi phí vận hành bằng lượng điện tiêu thụ nhân với giá mỗi kWh.
Lượng điện tiêu thụ bằng công suất đã cho chia cho hiệu suất đã tính.

Hãy cài đặt hàm `get_cost(<watts>,<power_factor>,<price>)` nhận vào một số nguyên lưu số watt, một `float` lưu hệ số công suất, và một `float` lưu giá mỗi kWh.
Sau đó hàm cần `return` chi phí vận hành thiết bị điện tử dưới dạng `float`.

```python
>>> get_cost(5000000, 80, 0.25)
0.3125
```
