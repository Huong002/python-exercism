# Gợi ý

## Tổng quan

- Thử thách này yêu cầu bạn tạo một [_stack_][Baeldung: The Stack Data Structure] bằng [danh sách liên kết đơn][singly linked list] (*singly linked list*).
- Khác với các stack được xây dựng trên `lists`, `collections.deque` hoặc `queue.LifoQueue`, chúng tôi yêu cầu bạn tạo các [`classes`][classes tutorial] `Node` và `LinkedList` tuỳ chỉnh để lưu trữ và liên kết các phần tử.

![Diagram representing a stack implemented with a linked list. A circle with a dashed border named New_Node is to the far left-hand side, with two dotted arrow lines pointing right-ward.  New_Node reads "(becomes head) - New_Node - next = node_6". The top dotted arrow line is labeled "push" and points to Node_6, above and to the right.  Node_6 reads "(current) head - Node_6 - next = node_5". The bottom dotted arrow line is labeled "pop" and points to a box that reads "gets removed on pop()". Node_6 has a solid arrow that points rightward to Node_5, which reads "Node_5 - next = node_4". Node_5 has a solid arrow pointing rightward to Node_4, which reads "Node_4 - next = node_3". This pattern continues until Node_1, which reads "(current) tail - Node_1 - next = None". Node_1 has a dotted arrow pointing rightward to a node that says "None".](https://assets.exercism.org/images/tracks/python/simple-linked-list/linked-list.svg)

- [Real Python: Linked Lists][Real Python Linked Lists], [Towards Data Science: Demystifying the Linked List][towards data science demystifying the linked list] và [ADS Stack in Python][Koder Dojo Coding an ADS Stack in Python] có thể hữu ích để bạn xem lại chi tiết về cách cài đặt.
- `LinkedList` của bạn nên nhận một đối số (*argument*) kiểu `list` trong _hàm khởi tạo_ (*constructor*), nhưng không nên dùng `list` để lưu trữ các nút hay phần tử.
- `len()` là một hàm tích hợp sẵn cho hầu hết các đối tượng Python.
Để các _đối tượng tuỳ chỉnh_ hỗ trợ `len()`, bạn cần định nghĩa method đặc biệt [`__len__`][__len__].
- Quá trình lặp (*iteration*) trong Python được hỗ trợ cho hầu hết các đối tượng kiểu dãy, container hoặc collection.
Để một đối tượng _tuỳ chỉnh_ hỗ trợ vòng lặp hoặc sắp xếp lại, bạn cần định nghĩa method đặc biệt `__iter__`.
Tài liệu [cài đặt một iterator cho một lớp][implementing iterators] có thể giúp chỉ cho bạn cách thực hiện.

[Baeldung: The Stack Data Structure]: https://www.baeldung.com/cs/stack-data-structure
[Koder Dojo Coding an ADS Stack in Python]: https://www.koderdojo.com/blog/coding-a-stack-abstract-data-structure-using-linked-list-in-python
[Real Python Linked Lists]: https://realpython.com/linked-lists-python/
[__len__]: https://docs.python.org/3/reference/datamodel.html#object.__len__]
[classes tutorial]: https://docs.python.org/3/tutorial/classes.html#tut-classes
[implementing iterators]: https://docs.python.org/3/tutorial/classes.html#iterators
[singly linked list]: https://towardsdatascience.com/python-linked-lists-c3622205da81
[towards data science demystifying the linked list]: https://towardsdatascience.com/demystifying-linked-list-258dfb9f2176
