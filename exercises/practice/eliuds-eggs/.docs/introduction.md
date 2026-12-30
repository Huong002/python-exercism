# Giới thiệu

Người bạn Eliud của bạn thừa kế một trang trại từ bà ngoại Tigist.
Bà của cô ấy là một nhà phát minh và có thói quen chế tạo mọi thứ theo cách quá mức phức tạp.
Chuồng gà có một màn hình số hiển thị một con số được mã hoá biểu thị vị trí của tất cả những quả trứng có thể nhặt.

Eliud nhờ bạn viết một chương trình hiển thị số lượng trứng thực tế có trong chuồng.

Thông tin vị trí được mã hoá theo cách sau:

1. Quét các vị trí đẻ trứng tiềm năng và đánh dấu `1` nếu có trứng hoặc `0` nếu là chỗ trống.
2. Chuyển đổi con số từ hệ nhị phân sang hệ thập phân.
3. Hiển thị kết quả lên màn hình.

## Ví dụ 1

![Bảy ổ đẻ trứng xếp thành một hàng, trong đó các ổ thứ nhất, thứ ba, thứ tư và thứ bảy đều có một quả trứng.](https://assets.exercism.org/images/exercises/eliuds-eggs/example-1-coop.svg)

```text
 _ _ _ _ _ _ _
|E| |E|E| | |E|
```

### Số nhị phân thu được

![1011001](https://assets.exercism.org/images/exercises/eliuds-eggs/example-1-binary.svg)

```text
 _ _ _ _ _ _ _
|1|0|1|1|0|0|1|
```

### Số thập phân trên màn hình

89

### Số trứng thực tế trong chuồng

4

## Ví dụ 2

![Bảy ổ đẻ trứng xếp thành một hàng, trong đó chỉ có ổ thứ tư có trứng.](https://assets.exercism.org/images/exercises/eliuds-eggs/example-2-coop.svg)

```text
 _ _ _ _ _ _ _
| | | |E| | | |
```

### Số nhị phân thu được

![0001000](https://assets.exercism.org/images/exercises/eliuds-eggs/example-2-binary.svg)

```text
 _ _ _ _ _ _ _
|0|0|0|1|0|0|0|
```

### Số thập phân trên màn hình

8

### Số trứng thực tế trong chuồng

1
