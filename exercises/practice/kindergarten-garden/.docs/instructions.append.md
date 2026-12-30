# Hướng dẫn bổ sung

## Cấu trúc bài tập này trên track Python

Các bài kiểm thử của bài tập này yêu cầu chương trình của bạn được cài đặt dưới dạng một [`class`][classes in python] có tên là Garden (_xem thêm [concept:python/classes]()_).
Nếu bạn chưa quen với lớp (*class*) trong Python, [hướng dẫn Real Python này][how-to-make-a-class] có thể là một điểm bắt đầu hữu ích.

`class` của bạn cần cài đặt một [`method`][methods] tên là `plants`, nhận tên một học sinh làm đối số (*argument*) và trả về `list` tên các loại cây thuộc về học sinh đó.


## Hàm khởi tạo (Constructors)

Để tạo khu vườn mẫu:

```python
[window][window][window]
VRCGVVRVCGGCCGVRGCVCGCGV
VRCCCGCRRGVCGCRVVCVGCGCV
```

trong các bài kiểm thử, nó sẽ được biểu diễn là `Garden("VRCGVVRVCGGCCGVRGCVCGCGV\nVRCCCGCRRGVCGCRVVCVGCGCV")`.

Để cách biểu diễn này hoạt động, `class` của bạn cần cài đặt một [phương thức đặc biệt][special-methods] là [`__init__()`][init].
Nếu bạn chưa quen với `__init__()` hoặc [_constructor_][what-is-a-constructor], tài liệu [class và instance objects][class vs instance objects in python] trong Python docs sẽ giải thích chi tiết hơn.


## Tham số mặc định

Trong một số bài kiểm thử, một `list` học sinh sẽ được truyền vào làm đối số cho `__init__()`.
Danh sách này sẽ ghi đè lên danh sách 12 học sinh mặc định trong đề bài.
Cả hai câu lệnh sau đều phải hoạt động với method `__init__()` của bạn:


```Python
# Make a garden based on the default 12-student roster.
Garden("VRCGVVRVCGGCCGVRGCVCGCGV\nVRCCCGCRRGVCGCRVVCVGCGCV") 

# Make a garden based on a 2-student roster.
Garden("VRCC\nVCGG", students=["Valorie", "Raven"]) 
```

Một hướng tiếp cận là đặt `list` học sinh làm [đối số mặc định][default argument values]; tài liệu Python mô tả chi tiết về `default parameters` khi giải thích về [định nghĩa hàm][function definitions].


[class vs instance objects in python]: https://docs.python.org/3/tutorial/classes.html#class-objects
[classes in python]: https://docs.python.org/3/tutorial/classes.html#a-first-look-at-classes
[default argument values]: https://docs.python.org/3/tutorial/controlflow.html#default-argument-values
[function definitions]: https://docs.python.org/3/reference/compound_stmts.html#function-definitions
[how-to-make-a-class]: https://realpython.com/python3-object-oriented-programming/#how-to-define-a-class-in-python
[init]: https://docs.python.org/3/reference/datamodel.html#object.__init__
[methods]: https://docs.python.org/3/tutorial/classes.html#class-definition-syntax
[special-methods]: https://docs.python.org/3.11/reference/datamodel.html#special-method-names
[what-is-a-constructor]: https://en.wikipedia.org/wiki/Constructor_(object-oriented_programming)
