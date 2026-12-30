# Gợi ý

## Chung

- [The Python Tutorial][the python tutorial] là một phần giới thiệu rất tốt.
- [PEP 8][pep8] là hướng dẫn phong cách code của Python.
- [PEP 257][PEP257] trình bày chi tiết các quy ước về docstring trong Python.
- [Số (*numbers*)][numbers] trong Python có thể là số nguyên (`int`), số thực dấu phẩy động (`float`), hoặc số phức (`complex`).


## 1. Định nghĩa thời gian nướng dự kiến theo phút

- Bạn cần [đặt tên][naming] cho một [hằng số (*constant*)][constants] và [gán][assignment] cho nó một giá trị [số nguyên][numbers].
  Hằng số này nên nằm ngay sau docstring ở đầu tệp.
  Nhớ xoá chú thích `#TODO` sau khi định nghĩa hằng số.

## 2. Tính thời gian nướng còn lại theo phút

- Bạn cần định nghĩa một [hàm (*function*)][defining functions] có một tham số (*parameter*) duy nhất biểu diễn thời gian đã trôi qua tính đến hiện tại.
- Dùng [toán tử toán học trừ][numbers] để trừ các giá trị.
- Hàm này cần [trả về một giá trị][return].

## 3. Tính thời gian chuẩn bị theo phút

- Bạn cần định nghĩa một [hàm][defining functions] có một tham số duy nhất biểu diễn số lớp lasagna.
- Dùng [toán tử toán học nhân][numbers] để nhân các giá trị.
- Bạn có thể định nghĩa một _hằng số_ `PREPARATION_TIME` cho số phút mỗi lớp thay vì dùng một ["số ma thuật (*magic number*)"][magic-numbers] trong code.
- Hàm này cần [trả về một giá trị][return].

## 4. Tính tổng thời gian nấu đã trôi qua (chuẩn bị + nướng) theo phút

- Bạn cần định nghĩa một [hàm][defining functions] có hai tham số.
- Hãy nhớ: bạn luôn có thể _gọi_ một hàm mình đã định nghĩa trước đó.
- Bạn có thể dùng [toán tử toán học cộng][python as a calculator] để cộng các giá trị.
- Hàm này cần [trả về một giá trị][return].

## 5. Cập nhật công thức với các ghi chú

- Việc [chú thích][comments] và [viết docstring][docstrings] rõ ràng theo chuẩn [PEP257][pep257] luôn được khuyến nghị.
- Một số ví dụ về docstring kiểu Google có thể xem trong tài liệu Sphinx của [napoleon module][napoleon].

[assignment]: https://docs.python.org/3/reference/simple_stmts.html#grammar-token-assignment-stmt
[comments]: https://realpython.com/python-comments-guide/
[constants]: https://stackoverflow.com/a/2682752
[defining functions]: https://docs.python.org/3/tutorial/controlflow.html#defining-functions
[docstrings]: https://docs.python.org/3/tutorial/controlflow.html#tut-docstrings
[magic-numbers]: https://en.wikipedia.org/wiki/Magic_number_(programming)
[naming]: https://realpython.com/python-variables/
[napoleon]: https://www.sphinx-doc.org/en/master/usage/extensions/napoleon.html#module-sphinx.ext.napoleon
[numbers]: https://docs.python.org/3/tutorial/introduction.html#numbers
[pep8]: https://www.python.org/dev/peps/pep-0008/
[pep257]: https://www.python.org/dev/peps/pep-0257/
[python as a calculator]: https://docs.python.org/3/tutorial/introduction.html#using-python-as-a-calculator
[return]: https://docs.python.org/3/reference/simple_stmts.html#return
[the python tutorial]: https://docs.python.org/3/tutorial/introduction.html
