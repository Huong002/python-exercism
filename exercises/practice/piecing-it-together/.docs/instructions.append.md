# Bổ sung hướng dẫn

## Cách bài tập này được triển khai trong Python

`jigsaw_data(puzzle)` nên nhận vào một `dict` chứa các thông tin đã biết về trò chơi ghép hình và trả về một `dict` chứa đầy đủ cả bảy trường được liệt kê ở trên.
Hãy dùng khoá `aspect_ratio` cho tỉ lệ khung hình, được biểu diễn dưới dạng **_số dấu phẩy động_**.
Các trường còn thiếu sẽ được lược bỏ khỏi `dict` đầu vào.

Ví dụ:

```python
>>> jigsaw_data({"rows": 3, "columns": 4})
{'pieces': 12, 'border': 10, 'inside': 2, 'rows': 3, 'columns': 4, 'aspect_ratio': 1.3333333333333333, 'format': 'landscape'}
```

Thứ tự các trường trong `dict` không quan trọng.
Các bài kiểm thử cho phép độ lệch tuyệt đối tối đa là `0.0000001` đối với tỉ lệ khung hình.

## Thông báo ngoại lệ

Bạn nên [ném ngoại lệ (*exception*) `ValueError`][value-error] kèm theo **thông báo có ý nghĩa** khi các thông tin được cung cấp không xác định được một trò chơi ghép hình duy nhất:

- Nếu có nhiều hơn một trò chơi ghép hình khớp với thông tin được cung cấp, hãy ném `ValueError("Insufficient data")`.
- Nếu không có trò chơi ghép hình nào khớp với tất cả thông tin được cung cấp, hãy ném `ValueError("Contradictory data")`.

Ví dụ, một trò chơi ghép hình không thể có ba hàng, bốn cột và mười ba mảnh ghép:

```python
raise ValueError("Contradictory data")
```

Các bài kiểm thử sẽ kiểm tra chính xác thông báo lỗi, vì vậy hãy xem kỹ kết quả mong đợi.

[value-error]: https://docs.python.org/3/library/exceptions.html#ValueError
