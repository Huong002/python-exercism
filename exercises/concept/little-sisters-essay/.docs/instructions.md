# Hướng dẫn

Trong bài tập này, bạn đang giúp em gái mình chỉnh sửa bài luận cho trường học.
Giáo viên muốn bài viết có dấu câu chính xác, ngữ pháp chuẩn và cách chọn từ hay.

Bạn có bốn nhiệm vụ để dọn dẹp và chỉnh sửa các chuỗi (*string*).

## 1. Viết hoa tiêu đề bài viết

Một bài luận hay đều cần có tiêu đề được định dạng đúng cách.
Triển khai hàm `capitalize_title(<title>)` nhận một tiêu đề kiểu `str` làm tham số (*parameter*) và viết hoa chữ cái đầu tiên của mỗi từ.
Hàm này cần trả về một `str` ở dạng chữ hoa đầu từ (title case).


```python
>>> capitalize_title("my hobbies")
"My Hobbies"
```

## 2. Kiểm tra xem mỗi câu có kết thúc bằng dấu chấm hay không

Bạn muốn đảm bảo dấu câu trong bài luận thật hoàn hảo.
Triển khai hàm `check_sentence_ending()` nhận `sentence` làm tham số.
Hàm này cần trả về một `bool`.


```python
>>> check_sentence_ending("I like to hike, bake, and read.")
True
```

## 3. Dọn dẹp khoảng trắng

Để bài luận trông chuyên nghiệp hơn, các khoảng trắng không cần thiết cần được xoá bỏ.
Triển khai hàm `clean_up_spacing()` nhận `sentence` làm tham số.
Hàm này cần xoá khoảng trắng thừa ở cả đầu và cuối câu, rồi trả về một chuỗi `str` câu mới đã được cập nhật.


```python
>>> clean_up_spacing(" I like to go on hikes with my dog.  ")
"I like to go on hikes with my dog."
```

## 4. Thay thế từ bằng từ đồng nghĩa

Để bài luận _hay hơn nữa_, bạn có thể thay thế một số tính từ bằng từ đồng nghĩa của chúng.
Viết hàm `replace_word_choice()` nhận các tham số `sentence`, `old_word`, và `new_word`.
Hàm này cần thay thế mọi lần xuất hiện của `old_word` bằng `new_word`, và trả về một `str` mới với câu đã được cập nhật.


```python
>>> replace_word_choice("I bake good cakes.", "good", "amazing")
"I bake amazing cakes."
```
