# Hướng dẫn

Cho trước hai `list` bất kỳ là `A` và `B`, hãy xác định xem:

- `list` `A` có bằng `list` `B` hay không; hoặc
- `list` `A` có chứa `list` `B` (`A` là superlist của `B`) hay không; hoặc
- `list` `A` có nằm trong `list` `B` (`A` là sublist của `B`) hay không; hoặc
- Không có trường hợp nào ở trên đúng, do đó hai `list` `A` và `B` không bằng nhau

Cụ thể, `list` `A` bằng `list` `B` nếu cả hai `list` có cùng các giá trị theo cùng một thứ tự.
`list` `A` là superlist của `B` nếu `A` chứa một dãy con liên tiếp các giá trị bằng `B`.
`list` `A` là sublist của `B` nếu `B` chứa một dãy con liên tiếp các giá trị bằng `A`.

Ví dụ:

- Nếu `A = []` và `B = []` (cả hai `list` đều rỗng), thì `A` và `B` bằng nhau
- Nếu `A = [1, 2, 3]` và `B = []`, thì `A` là superlist của `B`
- Nếu `A = []` và `B = [1, 2, 3]`, thì `A` là sublist của `B`
- Nếu `A = [1, 2, 3]` và `B = [1, 2, 3, 4, 5]`, thì `A` là sublist của `B`
- Nếu `A = [3, 4, 5]` và `B = [1, 2, 3, 4, 5]`, thì `A` là sublist của `B`
- Nếu `A = [3, 4]` và `B = [1, 2, 3, 4, 5]`, thì `A` là sublist của `B`
- Nếu `A = [1, 2, 3]` và `B = [1, 2, 3]`, thì `A` và `B` bằng nhau
- Nếu `A = [1, 2, 3, 4, 5]` và `B = [2, 3, 4]`, thì `A` là superlist của `B`
- Nếu `A = [1, 2, 4]` và `B = [1, 2, 3, 4, 5]`, thì `A` và `B` không bằng nhau
- Nếu `A = [1, 2, 3]` và `B = [1, 3, 2]`, thì `A` và `B` không bằng nhau
