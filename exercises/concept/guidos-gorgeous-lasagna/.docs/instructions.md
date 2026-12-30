# Hướng dẫn

Bạn sẽ viết một số code để hỗ trợ nấu món lasagna tuyệt ngon từ cuốn sách dạy nấu ăn yêu thích của bạn.

Bạn có năm nhiệm vụ, tất cả đều liên quan đến việc thực hiện công thức này.

<br>

~~~~exercism/note
Chúng tôi đã khởi tạo sẵn định nghĩa hàm đầu tiên trong tệp mẫu (*stub file*), nhưng bạn sẽ cần tự viết các định nghĩa hàm còn lại.
Bạn cũng sẽ cần tự định nghĩa mọi hằng số.
Hãy đọc kỹ các dòng chú thích `#TODO` trong tệp mẫu.
Khi hoàn thành một nhiệm vụ, hãy xoá chú thích `TODO` tương ứng.
~~~~

<br>

## 1. Định nghĩa thời gian nướng dự kiến theo phút dưới dạng hằng số

Định nghĩa [hằng số (*constant*)][constants] `EXPECTED_BAKE_TIME` biểu diễn số phút món lasagna cần nướng trong lò.
Theo sách dạy nấu ăn của bạn, món lasagna cần ở trong lò 40 phút:

```python
>>> print(EXPECTED_BAKE_TIME)
40
```

## 2. Tính thời gian nướng còn lại theo phút

Hoàn thiện hàm `bake_time_remaining()` nhận số phút thực tế món lasagna đã ở trong lò làm đối số (*argument*) và trả về số phút cần nướng thêm dựa trên hằng số `EXPECTED_BAKE_TIME`.

```python
>>> bake_time_remaining(30)
10
```


## 3. Tính thời gian chuẩn bị theo phút

Định nghĩa [hàm (*function*)][functions] `preparation_time_in_minutes()` nhận `number_of_layers` (số lớp bạn muốn thêm vào lasagna) làm đối số và trả về số phút bạn sẽ cần để chuẩn bị chúng.
Giả sử mỗi lớp mất 2 phút để chuẩn bị.

```python
>>> def preparation_time_in_minutes(number_of_layers):
        ...
        ...
        
>>> preparation_time_in_minutes(2)
4
```


## 4. Tính tổng thời gian đã trôi qua (chuẩn bị + nướng) theo phút

Định nghĩa hàm `elapsed_time_in_minutes()` nhận hai tham số (*parameter*) làm đối số:

- `number_of_layers` (_số lớp được thêm vào món lasagna_)
- `elapsed_bake_time` (_số phút món lasagna đã được nướng trong lò_).

Hàm này cần trả về tổng số phút bạn đã đứng bếp nấu nướng — bao gồm thời gian chuẩn bị các lớp cộng với thời gian lasagna đã nướng trong lò.


```python
>>> def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
        ...
        ...
        
>>> elapsed_time_in_minutes(3, 20)
26
```


## 5. Cập nhật công thức với các ghi chú

Quay lại công thức và bổ sung các "ghi chú" dưới dạng [docstring cho hàm][function-docstrings].

```python
def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Calculate the elapsed cooking time.
    
    Parameters:
        number_of_layers (int): The number of layers in the lasagna.
        elapsed_bake_time (int): Time the lasagna has been baking in the oven.
    
    Returns:
        int: The total time elapsed (in minutes) preparing and baking.

    This function takes two integers representing the number of lasagna 
    layers and the time already spent baking the lasagna. It calculates 
    the total elapsed minutes spent cooking (preparing + baking).
    
    """
```

[constants]: https://stackoverflow.com/a/2682752
[functions]: https://docs.python.org/3/tutorial/controlflow.html#defining-functions
[function-docstrings]: https://docs.python.org/3/tutorial/controlflow.html#documentation-strings
