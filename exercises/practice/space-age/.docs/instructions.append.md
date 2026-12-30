# Bổ sung hướng dẫn

Đối với lộ trình Python, bài tập này yêu cầu bạn tạo một _class_ `SpaceAge` (_[concept:python/classes]()_) bao gồm các method cho tất cả các hành tinh trong Hệ Mặt Trời.
Các method nên tuân theo quy ước đặt tên `on_<planet name>`.

Mỗi method nên `return` độ tuổi (_"trên" hành tinh đó_) tính bằng năm, làm tròn đến hai chữ số thập phân:

```python
#creating an instance with one billion seconds, and calling .on_earth().
>>> SpaceAge(1000000000).on_earth()

#This is one billion seconds on Earth in years
31.69
```

Để biết thêm thông tin về cách khởi tạo và sử dụng class, hãy xem:

- [**A First Look at Classes**][first look at classes] từ tài liệu Python.
- [**A Word About names and Objects**][names and objects] từ tài liệu Python.
- [**Objects, values, and types**][objects, values and types] trong tài liệu mô hình dữ liệu của Python.
- [**What is a Class?**][what is a class] từ trang web Python Morsels của Trey Hunner.

[first look at classes]: https://docs.python.org/3/tutorial/classes.html#a-first-look-at-classes
[names and objects]: https://docs.python.org/3/tutorial/classes.html#a-word-about-names-and-objects
[objects, values and types]: https://docs.python.org/3/reference/datamodel.html#objects-values-and-types
[what is a class]: https://www.pythonmorsels.com/what-is-a-class/
