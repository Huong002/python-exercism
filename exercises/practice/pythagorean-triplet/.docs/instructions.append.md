# Instructions append

~~~~exercism/note

Phần mô tả ở trên có nhắc đến [_tập hợp toán học_][math-sets], nhưng đồng thời cũng nêu rõ rằng một bộ ba Pythagoras {a, b, c} _**phải**_ được sắp thứ tự sao cho a < b < c (_thứ tự tăng dần_).

Điều này khiến [kiểu `set`][python-sets] của Python không phù hợp cho bài tập này, vì về bản chất nó _không có thứ tự_.
Thay vào đó, bạn nên trả về một [`list`][python-list] gồm các `list` (_ví dụ: `[[a, b, c]]`_).
Bạn có thể sinh các bộ ba theo bất kỳ thứ tự nào bạn muốn, vì thứ tự của `list` bao ngoài sẽ bị bỏ qua trong các bài test.

[math-sets]: https://en.wikipedia.org/wiki/Set_(mathematics)
[python-sets]: https://docs.python.org/3/tutorial/datastructures.html#sets
[python-list]: https://docs.python.org/3/tutorial/datastructures.html#more-on-lists
~~~~
