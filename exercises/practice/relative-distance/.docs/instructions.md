# Hướng dẫn

Nhiệm vụ của bạn là xác định bậc quan hệ (*degree of separation*) giữa hai cá nhân trong một cây phả hệ.
Điều này tương tự với ý tưởng văn hoá đại chúng rằng mọi diễn viên Hollywood đều [cách Kevin Bacon không quá sáu bậc][six-bacons].

- Bạn sẽ được cung cấp một đầu vào gồm tên của tất cả cha mẹ và con cái của họ.
- Mỗi tên là duy nhất, một người con _có thể_ có một hoặc hai cha mẹ.
- Bậc quan hệ được định nghĩa là số kết nối ngắn nhất từ một người đến người khác.
- Nếu hai cá nhân không có kết nối, hãy trả về giá trị biểu thị "không có mối quan hệ nào được biết đến."
  Vui lòng xem các trường hợp kiểm thử để biết cách triển khai thực tế.

## Ví dụ

Cho cây phả hệ sau:

```text
      ┌──────────┐            ┌──────────┐     ┌───────────┐
      │  Helena  │            │  Erdős   ├─────┤  Shusaku  │
      └───┬───┬──┘            └─────┬────┘     └────┬──────┘
      ┌───┘   └───────┐             └───────┬───────┘
┌─────┴────┐     ┌────┴───┐           ┌─────┴────┐
│   Isla   ├─────┤ Tariq  │           │   Kevin  │
└────┬─────┘     └────┬───┘           └──────────┘
     │                │
┌────┴────┐      ┌────┴───┐
│   Uma   │      │ Morphy │
└─────────┘      └────────┘
```

Bậc quan hệ giữa Tariq và Uma là 2 (Tariq → Isla → Uma).
Không có mối quan hệ nào được biết đến giữa Isla và Kevin, vì không có kết nối nào trong dữ liệu đã cho.
Bậc quan hệ giữa Uma và Isla là 1.

~~~~exercism/note
Isla và Tariq là anh chị em ruột và có bậc quan hệ là 1.
Tương tự, bản triển khai này sẽ trả về bậc quan hệ là 2 giữa bạn và anh em trai của cha bạn.
~~~~

[six-bacons]: https://en.wikipedia.org/wiki/Six_Degrees_of_Kevin_Bacon
