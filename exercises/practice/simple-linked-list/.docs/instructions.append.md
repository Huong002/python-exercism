# Hướng dẫn bổ sung

## Cách bài tập này được cấu trúc trong Python

Mặc dù `stacks` và `queues` có thể được cài đặt bằng `lists`, `collections.deque`, `queue.LifoQueue` và `multiprocessing.Queue`, bài tập này yêu cầu một [stack "Vào sau, Ra trước" (`LIFO`)][baeldung: the stack data structure] sử dụng một [danh sách liên kết đơn][singly linked list] _tự tạo_:

<br>

![Diagram representing a stack implemented with a linked list. A circle with a dashed border named New_Node is to the far left-hand side, with two dotted arrow lines pointing right-ward.  New_Node reads "(becomes head) - New_Node - next = node_6". The top dotted arrow line is labeled "push" and points to Node_6, above and to the right.  Node_6 reads "(current) head - Node_6 - next = node_5". The bottom dotted arrow line is labeled "pop" and points to a box that reads "gets removed on pop()". Node_6 has a solid arrow that points rightward to Node_5, which reads "Node_5 - next = node_4". Node_5 has a solid arrow pointing rightward to Node_4, which reads "Node_4 - next = node_3". This pattern continues until Node_1, which reads "(current) tail - Node_1 - next = None". Node_1 has a dotted arrow pointing rightward to a node that says "None".](https://assets.exercism.org/images/tracks/python/simple-linked-list/linked-list.svg)

<br>

Không nên nhầm lẫn điều này với một [stack `LIFO` sử dụng mảng động hoặc danh sách][lifo stack array], vốn có thể dùng `list`, `queue` hoặc `array` ở bên dưới.
Các `stacks` dựa trên mảng động có vị trí `head` khác, độ phức tạp thời gian (Big-O) và mức tiêu thụ bộ nhớ khác nhau.

<br>

![Diagram representing a stack implemented with an array/dynamic array. A box with a dashed border named New_Node is to the far right-hand side, with two dotted arrow lines pointing left-ward.  New_Node reads "(becomes head) -  New_Node". The top dotted arrow line is labeled "append" and points to Node_6, above and to the left.  Node_6 reads "(current) head - Node_6". The bottom dotted arrow line is labeled "pop" and points to a box with a dotted outline that reads "gets removed on pop()". Node_6 has a solid arrow that points leftward to Node_5. Node_5 has a solid arrow pointing leftward to Node_4. This pattern continues until Node_1, which reads "(current) tail - Node_1".](https://assets.exercism.org/images/tracks/python/simple-linked-list/linked_list_array.svg)

<br>

Hãy xem hai câu hỏi trên Stack Overflow này để biết thêm một số cân nhắc: [Array-Based vs List-Based Stacks and Queues][stack overflow: array-based vs list-based stacks and queues] và [Differences between Array Stack, Linked Stack, and Stack][stack overflow: what is the difference between array stack, linked stack, and stack].
Để biết thêm chi tiết về danh sách liên kết, `LIFO` stack và các kiểu dữ liệu trừu tượng (`ADT`) khác trong Python:

- [Baeldung: Linked-list Data Structures][baeldung linked lists] (_trình bày nhiều cách cài đặt_)
- [Geeks for Geeks: Stack with Linked List][geeks for geeks stack with linked list]
- [Mosh on Abstract Data Structures][mosh data structures in python] (_trình bày nhiều `ADT`, không chỉ danh sách liên kết_)

<br>

## Lớp (Classes) trong Python

Cách cài đặt "chuẩn" của một danh sách liên kết trong Python thường yêu cầu một hoặc nhiều `classes`.
Để có phần giới thiệu hay về `classes`, hãy xem [concept:python/classes]() và bài tập đi kèm [exercise:python/ellens-alien-game](), hoặc [mục Class trong Hướng dẫn Python chính thức][classes tutorial].

<br>

## Các method đặc biệt trong Python

Các bài kiểm thử cho bài tập này sẽ gọi `len()` trên `LinkedList` của bạn.
Để `len()` hoạt động, bạn cần tạo một method đặc biệt `__len__`.
Để biết chi tiết về cách cài đặt các method đặc biệt hoặc "dunder" trong Python, hãy xem [Python Docs: Basic Object Customization][basic customization] và [Python Docs: object.**len**(self)][__len__].

<br>

## Xây dựng một Iterator

Để hỗ trợ lặp qua hoặc đảo ngược `LinkedList` của bạn, bạn cần cài đặt method đặc biệt `__iter__`.
Hãy xem [cài đặt một iterator cho một lớp][custom iterators] để biết chi tiết cách thực hiện.

<br>

## Tuỳ chỉnh và phát sinh ngoại lệ

Đôi khi bạn cần vừa [tuỳ chỉnh][customize errors] vừa [`raise`][raising exceptions] các ngoại lệ (*exception*) trong mã nguồn của mình.
Khi làm điều này, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ rất nhiều cho việc debug.

Các ngoại lệ tuỳ chỉnh có thể được tạo thông qua các lớp ngoại lệ mới (xem [`classes`][classes tutorial] để biết thêm chi tiết), thường là các lớp con của [`Exception`][exception base class].

Trong những trường hợp bạn biết nguồn gốc lỗi sẽ kế thừa từ một _kiểu_ ngoại lệ nào đó, bạn có thể chọn thừa kế (*inheritance*) từ một trong các [`built in error types`][built-in errors] nằm dưới lớp _Exception_.
Khi phát sinh lỗi, bạn vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn tạo một _ngoại lệ tuỳ chỉnh_ để được [phát sinh][raise statement]/"ném" ra khi danh sách liên kết của bạn bị **rỗng**.
Các bài kiểm thử sẽ chỉ vượt qua nếu bạn tuỳ chỉnh đúng các ngoại lệ phù hợp, `raise` các ngoại lệ đó và kèm theo các thông báo lỗi phù hợp.

Để tuỳ chỉnh một _ngoại lệ_ chung, hãy tạo một `class` thừa kế từ `Exception`.
Khi phát sinh ngoại lệ tuỳ chỉnh kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:

```python
# subclassing Exception to create EmptyListException
class EmptyListException(Exception):
    """Exception raised when the linked list is empty.

    message: explanation of the error.

    """
    def __init__(self, message):
        self.message = message

# raising an EmptyListException
raise EmptyListException("The list is empty.")
```

[__len__]: https://docs.python.org/3/reference/datamodel.html#object.__len__
[baeldung linked lists]: https://www.baeldung.com/cs/linked-list-data-structure
[baeldung: the stack data structure]: https://www.baeldung.com/cs/stack-data-structure
[basic customization]: https://docs.python.org/3/reference/datamodel.html#basic-customization
[built-in errors]: https://docs.python.org/3/library/exceptions.html#base-classes
[classes tutorial]: https://docs.python.org/3/tutorial/classes.html#tut-classes
[custom iterators]: https://docs.python.org/3/tutorial/classes.html#iterators
[customize errors]: https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions
[exception base class]: https://docs.python.org/3/library/exceptions.html#Exception
[geeks for geeks stack with linked list]: https://www.geeksforgeeks.org/implement-a-stack-using-singly-linked-list/
[lifo stack array]: https://www.scaler.com/topics/stack-in-python/
[mosh data structures in python]: https://programmingwithmosh.com/data-structures/data-structures-in-python-stacks-queues-linked-lists-trees/
[raise statement]: https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement
[raising exceptions]: https://docs.python.org/3/tutorial/errors.html#raising-exceptions
[singly linked list]: https://blog.boot.dev/computer-science/building-a-linked-list-in-python-with-examples/
[stack overflow: array-based vs list-based stacks and queues]: https://stackoverflow.com/questions/7477181/array-based-vs-list-based-stacks-and-queues?rq=1
[stack overflow: what is the difference between array stack, linked stack, and stack]: https://stackoverflow.com/questions/22995753/what-is-the-difference-between-array-stack-linked-stack-and-stack
