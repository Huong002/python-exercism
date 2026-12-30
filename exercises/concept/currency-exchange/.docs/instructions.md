# Hướng dẫn

Người bạn Chandler của bạn dự định đi du lịch đến nhiều quốc gia thú vị trên thế giới.
Đáng tiếc là kỹ năng toán của Chandler không tốt lắm.
Cậu ấy khá lo lắng về việc bị lừa tại các quầy đổi tiền trong chuyến đi - và muốn bạn viết giúp một máy tính đổi tiền.
Dưới đây là các yêu cầu của cậu ấy cho ứng dụng:

## 1. Ước tính giá trị sau khi đổi tiền

Tạo hàm `exchange_money()` nhận 2 tham số (*parameter*):

1. `budget`: Số tiền bạn dự định mang đi đổi.
2. `exchange_rate`: Số tiền nội tệ tương đương với một đơn vị ngoại tệ.

Hàm này cần trả về giá trị số tiền sau khi quy đổi.

**Lưu ý:** Nếu tiền của bạn là USD và bạn muốn đổi USD sang EUR với tỉ giá `1.20`, thì `1.20 USD == 1 EUR`.

```python
>>> exchange_money(127.5, 1.2)
106.25
```

## 2. Tính tiền còn lại sau khi đổi tiền

Tạo hàm `get_change()` nhận 2 tham số:

1. `budget`: Số tiền ban đầu trước khi đổi.
2. `exchanging_value`: Số tiền được *rút* từ ngân sách để đem đi đổi.

Hàm này cần trả về số tiền *còn lại* trong ngân sách.

```python
>>> get_change(127.5, 120)
7.5
```

## 3. Tính giá trị các tờ tiền

Tạo hàm `get_value_of_bills()` nhận 2 tham số:

1. `denomination`: Mệnh giá của một tờ tiền.
2. `number_of_bills`: Tổng số tờ tiền.

Quầy đổi tiền này chỉ giao dịch tiền mặt theo các mệnh giá nhất định.
Tổng số tiền bạn nhận được phải chia hết cho giá trị của một "tờ tiền" hoặc đơn vị, do đó có thể để lại một phần lẻ hoặc phần dư.
Hàm của bạn chỉ cần trả về tổng giá trị các tờ tiền (_không tính phần lẻ_) mà quầy sẽ trả lại.
Không may là quầy đổi tiền sẽ giữ lại phần dư/tiền lẻ như một khoản phụ thu.

```python
>>> get_value_of_bills(5, 128)
640
```

## 4. Tính số lượng tờ tiền

Tạo hàm `get_number_of_bills()` nhận `amount` và `denomination`.

Hàm này cần trả về _số lượng tờ tiền_ mà bạn có thể nhận được trong phạm vi _số tiền_ đã cho.
Nói cách khác: có bao nhiêu _tờ tiền nguyên vẹn_ vừa với số tiền ban đầu?
Hãy nhớ — bạn chỉ có thể nhận được _tờ tiền nguyên vẹn_, không phải một phần của tờ tiền, vì vậy hãy chia cho phù hợp.
Thực chất, bạn đang làm tròn _xuống_ đến tờ tiền/mệnh giá nguyên gần nhất.

```python
>>> get_number_of_bills(127.5, 5)
25
```

## 5. Tính phần tiền lẻ còn lại sau khi đổi sang tờ tiền

Tạo hàm `get_leftover_of_bills()` nhận `amount` và `denomination`.

Hàm này cần trả về _số tiền lẻ còn lại_ không thể trả lại từ _số tiền_ ban đầu với mệnh giá tờ tiền đã cho.
Điều rất quan trọng là phải biết chính xác quầy đổi tiền sẽ giữ lại bao nhiêu.

```python
>>> get_leftover_of_bills(127.5, 20)
7.5
```

## 6. Tính giá trị có thể đổi được

Tạo hàm `exchangeable_value()` nhận `budget`, `exchange_rate`, `spread`, và `denomination`.

Tham số `spread` là *phần trăm phí đổi tiền*, được viết dưới dạng số nguyên.
Cần chuyển đổi nó sang số thập phân bằng cách chia cho 100.
Nếu `1.00 EUR == 1.20 USD` và *spread* là `10`, tỉ giá thực tế sẽ là: `1.00 EUR == 1.32 USD` vì 10% của 1.20 là 0.12, và khoản phí bổ sung này được cộng vào tỉ giá.

Hàm này cần trả về giá trị tối đa của loại tiền mới sau khi tính *tỉ giá* cộng với *spread*.
Hãy nhớ rằng *mệnh giá* tiền tệ là một số nguyên và không thể chia nhỏ.

**Lưu ý:** Giá trị trả về phải có kiểu `int`.

```python
>>> exchangeable_value(127.25, 1.20, 10, 20)
80
>>> exchangeable_value(127.25, 1.20, 10, 5)
95
```
