# Hướng dẫn

Nhiệm vụ của bạn là viết mã để tính toán điểm năng lượng được thưởng cho người chơi khi họ hoàn thành một màn chơi.

Số điểm được thưởng phụ thuộc vào hai yếu tố:

- Màn chơi (một con số) mà người chơi đã hoàn thành.
- Giá trị cơ bản của mỗi vật phẩm phép thuật mà người chơi thu thập được trong màn chơi đó.

Điểm năng lượng được thưởng theo các quy tắc sau:

1. Với mỗi vật phẩm phép thuật, lấy giá trị cơ bản và tìm tất cả các bội số của giá trị đó nhỏ hơn số thứ tự của màn chơi.
2. Kết hợp các tập hợp số lại với nhau.
3. Loại bỏ mọi giá trị trùng lặp.
4. Tính tổng tất cả các số còn lại.

Hãy xem xét một ví dụ:

**Người chơi hoàn thành màn 20 và tìm thấy hai vật phẩm phép thuật có giá trị cơ bản là 3 và 5.**

Để tính điểm năng lượng mà người chơi nhận được, chúng ta cần tìm tất cả các bội số duy nhất của các giá trị cơ bản này mà nhỏ hơn 20.

- Các bội số của 3 nhỏ hơn 20: `{3, 6, 9, 12, 15, 18}`
- Các bội số của 5 nhỏ hơn 20: `{5, 10, 15}`
- Kết hợp các tập hợp và loại bỏ phần tử trùng lặp: `{3, 5, 6, 9, 10, 12, 15, 18}`
- Tính tổng các bội số duy nhất: `3 + 5 + 6 + 9 + 10 + 12 + 15 + 18 = 78`
- Do đó, người chơi nhận được **78** điểm năng lượng khi hoàn thành màn 20 và tìm thấy hai vật phẩm phép thuật có giá trị cơ bản là 3 và 5.
