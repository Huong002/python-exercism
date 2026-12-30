# Hướng dẫn

Bạn là trợ giảng đang chấm bài thi của học sinh.
Việc theo dõi kết quả thủ công vừa nhàm chán vừa dễ sai sót.
Bạn quyết định làm mọi thứ thú vị hơn một chút bằng cách viết một số hàm để đếm và tính toán kết quả cho cả lớp.

## 1. Làm tròn điểm số

Mặc dù bạn có thể cho "điểm thành phần" ở từng câu hỏi, điểm tổng kết bài thi phải là `int`.
Vì vậy trước khi làm bất kỳ việc gì khác với điểm của lớp, bạn cần duyệt qua các điểm và chuyển mọi điểm `float` thành `int`.
May mắn thay, Python có sẵn hàm [`round()`][round] để bạn sử dụng.

Hãy tạo hàm `round_scores(student_scores)` nhận một `list` gồm `student_scores`.
Hàm này cần _tiêu thụ_ `list` đầu vào và `return` một `list` mới với tất cả điểm đã được chuyển thành `int`.
Thứ tự của các điểm trong `list` kết quả không quan trọng.

```python
>>> student_scores = [90.33, 40.5, 55.44, 70.05, 30.55, 25.45, 80.45, 95.3, 38.7, 40.3]
>>> round_scores(student_scores)
...
[40, 39, 95, 80, 25, 31, 70, 55, 40, 90]
```

## 2. Học sinh không đạt

Khi đang chấm bài, bạn nhận thấy một số học sinh không đạt kết quả như kỳ vọng.
Nhưng bạn bị phân tâm và quên ghi lại chính xác có _bao nhiêu_ học sinh như vậy.

Hãy tạo hàm `count_failed_students(student_scores)` nhận một `list` gồm `student_scores`.
Hàm này cần đếm số học sinh có điểm không đạt và trả về số lượng đó dưới dạng một số nguyên.
Một học sinh cần đạt điểm lớn hơn **40** mới qua môn.

```python
>>> count_failed_students(student_scores=[90,40,55,70,30,25,80,95,38,40])
5
```

## 3. Nhóm điểm "cao nhất"

Giáo viên mà bạn đang hỗ trợ muốn tìm nhóm học sinh đạt kết quả "cao nhất" trong kỳ thi này.
Tiêu chí "cao nhất" có thể thay đổi, nên bạn cần tìm các điểm số **lớn hơn hoặc bằng** ngưỡng hiện tại.

Hãy tạo hàm `above_threshold(student_scores, threshold)` nhận `student_scores` (một `list` các điểm số) và `threshold` (ngưỡng "điểm cao") làm tham số (*parameter*).
Hàm này cần trả về một `list` gồm tất cả các điểm `>=` với `threshold`.

```python
>>> above_threshold(student_scores=[90,40,55,70,30,68,70,75,83,96], threshold=75)
[90,75,83,96]
```

## 4. Tính thang điểm chữ

Giáo viên bạn đang hỗ trợ thích chấm cả điểm chữ lẫn điểm số.
Vì học sinh hiếm khi đạt 100 điểm trong bài thi, các ngưỡng dưới của "điểm chữ" được tính dựa trên điểm cao nhất đạt được, và chia đều khoảng cách giữa điểm cao nhất với ngưỡng trượt **<= 40**.

Hãy tạo hàm `letter_grades(highest)` nhận điểm "cao nhất" trong kỳ thi làm đối số (*argument*), và trả về một `list` gồm các ngưỡng điểm dưới cho từng bậc điểm kiểu Mỹ: `["D", "C", "B", "A"]`.


```python
"""Where the highest score is 100, and failing is <= 40.
       "F" <= 40
 41 <= "D" <= 55
 56 <= "C" <= 70
 71 <= "B" <= 85
 86 <= "A" <= 100
"""

>>> letter_grades(highest=100)
[41, 56, 71, 86]


"""Where the highest score is 88, and failing is <= 40.
       "F" <= 40
 41 <= "D" <= 52
 53 <= "C" <= 64
 65 <= "B" <= 76
 77 <= "A" <= 88
"""

>>> letter_grades(highest=88)
[41, 53, 65, 77]
```

## 5. Ghép tên với điểm số

Bạn có một danh sách điểm thi xếp theo thứ tự giảm dần, và một danh sách tên học sinh khác cũng được xếp giảm dần theo điểm thi của họ.
Bạn muốn ghép tên từng học sinh với điểm thi tương ứng và in ra bảng xếp hạng chung của cả lớp.

Hãy tạo hàm `student_ranking(student_scores, student_names)` với hai tham số `student_scores` và `student_names`.
Ghép từng tên học sinh trong `list` `student_names` với điểm của họ trong `list` `student_scores`.
Bạn có thể giả định mỗi `list` đối số đều được sắp xếp từ điểm cao nhất đến thấp nhất.
Hàm cần trả về một `list` các chuỗi có định dạng `<rank>. <student name>: <student score>`.

```python
>>> student_scores = [100, 99, 90, 84, 66, 53, 47]
>>> student_names =  ['Joci', 'Sara','Kora','Jan','John','Bern', 'Fred']
>>> student_ranking(student_scores, student_names)
...
['1. Joci: 100', '2. Sara: 99', '3. Kora: 90', '4. Jan: 84', '5. John: 66', '6. Bern: 53', '7. Fred: 47']
```

## 6. Điểm "tuyệt đối"

Mặc dù điểm "tuyệt đối" 100 khá hiếm trong kỳ thi, việc biết liệu có ít nhất một học sinh đạt được hay không vẫn rất thú vị.

Hãy tạo hàm `perfect_score(student_info)` với tham số `student_info`.
`student_info` là một `list` các danh sách chứa tên và điểm của từng học sinh: `[["Charles", 90], ["Tony", 80]]`.
Hàm cần `return` cặp `[<name>, <score>]` _đầu tiên_ của học sinh đạt 100 điểm.

Nếu không tìm thấy điểm 100 nào trong `student_info`, hàm phải trả về một `list` rỗng `[]`.

```python
>>> perfect_score(student_info=[["Charles", 90], ["Tony", 80], ["Alex", 100]])
["Alex", 100]

>>> perfect_score(student_info=[["Charles", 90], ["Tony", 80]])
[]
```

[round]: https://docs.python.org/3/library/functions.html#round
