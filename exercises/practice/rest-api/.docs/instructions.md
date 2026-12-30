# Hướng dẫn

Triển khai một RESTful API để theo dõi các khoản vay nợ (IOU).

Bốn người bạn cùng phòng có thói quen vay tiền qua lại thường xuyên và gặp khó khăn trong việc nhớ ai nợ ai, và nợ bao nhiêu.

Nhiệm vụ của bạn là triển khai một [RESTful API][restful-wikipedia] đơn giản nhận các [IOU][iou] dưới dạng yêu cầu POST và có thể trả về thông tin tổng hợp được chỉ định qua các yêu cầu GET.

## Đặc tả API

### Đối tượng User

```json
{
  "name": "Adam",
  "owes": {
    "Bob": 12.0,
    "Chuck": 4.0,
    "Dan": 9.5
  },
  "owed_by": {
    "Bob": 6.5,
    "Dan": 2.75
  },
  "balance": "<(total owed by other users) - (total owed to other users)>"
}
```

### Các phương thức

| Mô tả                      | HTTP Method | URL    | Định dạng payload                                                         | Phản hồi không có payload              | Phản hồi có payload                                                             |
| -------------------------- | ----------- | ------ | ------------------------------------------------------------------------- | -------------------------------------- | ------------------------------------------------------------------------------- |
| Danh sách thông tin user   | GET         | /users | `{"users":["Adam","Bob"]}`                                                | `{"users":<List of all User objects>}` | `{"users":<List of User objects for <users> (sorted by name)>}`                 |
| Tạo user                   | POST        | /add   | `{"user":<name of new user (unique)>}`                                    | N/A                                    | `<User object for new user>`                                                    |
| Tạo IOU                    | POST        | /iou   | `{"lender":<name of lender>,"borrower":<name of borrower>,"amount":5.25}` | N/A                                    | `{"users":<updated User objects for <lender> and <borrower> (sorted by name)>}` |

## Tài nguyên khác

- [Hướng dẫn REST API][restfulapi]
- Các RESTful API mẫu
  - [GitHub][github-rest]
  - [Reddit][reddit-rest]

[restful-wikipedia]: https://en.wikipedia.org/wiki/Representational_state_transfer
[iou]: https://en.wikipedia.org/wiki/IOU
[github-rest]: https://docs.github.com/en/rest
[reddit-rest]: https://web.archive.org/web/20231202231149/https://www.reddit.com/dev/api/
[restfulapi]: https://restfulapi.net/
