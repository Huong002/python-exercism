# Hướng dẫn

Nhiệm vụ của bạn là ước tính xác suất của nghịch lý ngày sinh (*birthday paradox*).

Để làm điều này, bạn cần:

- Sinh ngẫu nhiên các ngày tháng năm sinh.
- Kiểm tra xem một tập hợp các ngày tháng năm sinh được sinh ngẫu nhiên có chứa ít nhất hai ngày trùng ngày sinh hay không.
- Ước tính xác suất để ít nhất hai người trong một nhóm có cùng ngày sinh đối với các kích thước nhóm khác nhau.

~~~~exercism/note
Ngày tháng năm sinh bao gồm đầy đủ năm, tháng và ngày sinh, trong khi ngày sinh chỉ đề cập đến tháng và ngày, vốn lặp lại hằng năm.
Hai ngày tháng năm sinh có cùng tháng và ngày sẽ tương ứng với cùng một ngày sinh.
~~~~

~~~~exercism/caution
Nghịch lý ngày sinh giả định rằng:

- Có 365 ngày sinh có thể xảy ra (không tính năm nhuận).
- Mỗi ngày sinh có khả năng xảy ra như nhau (phân phối đều).

Cách cài đặt của bạn phải tuân theo các giả định này.
~~~~
