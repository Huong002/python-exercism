# Hướng dẫn

Nhiệm vụ của bạn là chuyển đổi một số thành các âm thanh giọt mưa tương ứng.

Nếu một số cho trước:

- chia hết cho 3, thêm "Pling" vào kết quả.
- chia hết cho 5, thêm "Plang" vào kết quả.
- chia hết cho 7, thêm "Plong" vào kết quả.
- **không** chia hết cho 3, 5 hoặc 7, kết quả phải là con số đó dưới dạng chuỗi.

## Ví dụ

- 28 chia hết cho 7, nhưng không chia hết cho 3 hay 5, nên kết quả sẽ là `"Plong"`.
- 30 chia hết cho 3 và 5, nhưng không chia hết cho 7, nên kết quả sẽ là `"PlingPlang"`.
- 34 không chia hết cho 3, 5 hay 7, nên kết quả sẽ là `"34"`.

~~~~exercism/note
Một cách phổ biến để kiểm tra xem một số có chia hết cho số khác hay không là so sánh [phần dư][remainder] hoặc [modulo][modulo] với số 0.
Hầu hết các ngôn ngữ lập trình đều cung cấp toán tử hoặc hàm cho một (hoặc cả hai) phép toán này.

[remainder]: https://exercism.org/docs/programming/operators/remainder
[modulo]: https://en.wikipedia.org/wiki/Modulo_operation
~~~~
