# Giới thiệu

Dictionary (`dict`) trong Python là một cấu trúc dữ liệu ánh xạ các _khoá_ [hashable][term-hashable] tới các _giá trị_, và được biết đến trong các ngôn ngữ lập trình khác là [bảng băm][hashtable-wikipedia] có thể thay đổi kích thước, hashmap, hoặc [mảng kết hợp][associative-array].
Dictionary là [kiểu ánh xạ][mapping-types-dict] tích hợp sẵn duy nhất của Python.


Các `keys` phải là hashable và duy nhất trong toàn bộ dictionary.
Kiểu của khoá có thể là `number`, `str`, hoặc `tuple` (chứa các giá trị _bất biến_ (*immutable*)).
Chúng không thể chứa các cấu trúc dữ liệu _khả biến_ (*mutable*) như `list`, `dict`, hoặc `set`.
Từ Python 3.7 trở đi, thứ tự khoá của `dict` được đảm bảo đúng theo thứ tự các mục được chèn vào.

Các `values` có thể thuộc bất kỳ kiểu dữ liệu hoặc cấu trúc nào.
Giá trị cũng có thể lồng nhau _tuỳ ý_, nên chúng có thể chứa các danh sách lồng nhau, dictionary con, và các cấu trúc dữ liệu tuỳ chỉnh hoặc phức hợp khác.

Khi có một `key`, dictionary có thể truy xuất `value` trong thời gian hằng số (tính trung bình, _không phụ thuộc vào số lượng phần tử_).
So với việc tìm kiếm một giá trị trong `list` hoặc `array` (_mà không biết vị trí `index`_), một `dict` sử dụng nhiều bộ nhớ hơn đáng kể nhưng có tốc độ truy xuất rất nhanh.

Dictionary đặc biệt hữu ích trong các tình huống tập hợp phần tử lớn và cần được truy cập, cập nhật thường xuyên.


[associative-array]: https://en.wikipedia.org/wiki/Associative_array#:~:text=In%20computer%20science%2C%20an%20associative,a%20function%20with%20finite%20domain.
[hashtable-wikipedia]: https://en.wikipedia.org/wiki/Hash_table
[mapping-types-dict]: https://docs.python.org/3/library/stdtypes.html#mapping-types-dict
[term-hashable]: https://docs.python.org/3/glossary.html#term-hashable
