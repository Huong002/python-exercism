# Hướng dẫn

Để khuyến khích bán thêm nhiều cuốn sách khác nhau trong bộ sách nổi tiếng gồm 5 tập, một hiệu sách quyết định áp dụng giảm giá khi mua nhiều sách.

Một bản của bất kỳ cuốn nào trong năm cuốn đều có giá $8.

Tuy nhiên, nếu bạn mua 2 cuốn khác nhau, bạn được giảm giá 5% cho hai cuốn đó.

Nếu bạn mua 3 cuốn khác nhau, bạn được giảm giá 10%.

Nếu bạn mua 4 cuốn khác nhau, bạn được giảm giá 20%.

Nếu bạn mua đủ cả 5 cuốn, bạn được giảm giá 25%.

Lưu ý rằng nếu bạn mua 4 cuốn, trong đó có 3 tựa sách khác nhau, bạn chỉ được giảm 10% cho 3 cuốn tạo thành một bộ, còn cuốn thứ tư vẫn có giá $8.

Nhiệm vụ của bạn là viết mã để tính giá của bất kỳ giỏ hàng nào (chỉ chứa sách cùng một bộ) sao cho mức giảm giá là lớn nhất có thể.

Ví dụ, giỏ sách này có giá bao nhiêu?

- 2 bản của cuốn thứ nhất
- 2 bản của cuốn thứ hai
- 2 bản của cuốn thứ ba
- 1 bản của cuốn thứ tư
- 1 bản của cuốn thứ năm

Một cách nhóm 8 cuốn sách này là:

- 1 nhóm 5 cuốn (cuốn 1, 2, 3, 4, 5)
- 1 nhóm 3 cuốn (cuốn 1, 2, 3)

Cách này cho tổng cộng:

- 5 cuốn được giảm giá 25%
- 3 cuốn được giảm giá 10%

Kết quả là:

- 5 × (100% - 25%) × $8 = 5 × $6,00 = $30,00, cộng với
- 3 × (100% - 10%) × $8 = 3 × $7,20 = $21,60

Tổng bằng $51,60.

Tuy nhiên, một cách khác để nhóm 8 cuốn sách này là:

- 1 nhóm 4 cuốn (cuốn 1, 2, 3, 4)
- 1 nhóm 4 cuốn (cuốn 1, 2, 3, 5)

Cách này cho tổng cộng:

- 4 cuốn được giảm giá 20%
- 4 cuốn được giảm giá 20%

Kết quả là:

- 4 × (100% - 20%) × $8 = 4 × $6,40 = $25,60, cộng với
- 4 × (100% - 20%) × $8 = 4 × $6,40 = $25,60

Tổng bằng $51,20.

Và $51,20 là mức giá có chiết khấu lớn nhất.
