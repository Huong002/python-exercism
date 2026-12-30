<a id="test-driven-development"></a>
# Phát triển hướng kiểm thử (Test-Driven Development)

Phát triển hướng kiểm thử ([TDD][TDD]) là một phong cách lập trình trong đó bạn viết các bài kiểm thử trước để dẫn dắt quá trình triển khai (_viết code_) của chương trình.

Trước tiên, một hoặc nhiều bài kiểm thử (_đặc biệt là [unit test][unit tests]_) được viết ra.
Các bài kiểm thử này nhằm bao phủ một khía cạnh hành vi của chương trình, có thể nhỏ chỉ như một hàm hoặc một method đơn lẻ.
Việc viết bài kiểm thử là cách chuyển đổi yêu cầu chương trình và kiến trúc tổng thể thành đoạn code cụ thể (_một bản triển khai_):

1. Chạy các bài kiểm thử và chúng cần thất bại — vì code chưa được triển khai.
2. Viết code rồi chạy lại các bài kiểm thử.
3. Nếu các bài kiểm thử đạt (*pass*), thì việc triển khai hành vi đó tạm thời hoàn tất.
4. Nếu các bài kiểm thử _chưa_ đạt, hãy debug code rồi chạy lại các bài kiểm thử.
5. (Có thể) viết thêm các bài kiểm thử để bao phủ những trường hợp chưa nghĩ tới ban đầu.
6. Lặp lại chu trình kiểm thử và viết code cho đến khi mọi bài kiểm thử cần thiết đều được bổ sung và đạt, khi đó bản triển khai cho khía cạnh hành vi này tạm thời hoàn tất.


<a id="refactoring"></a>
## Tái cấu trúc mã nguồn (Refactoring)

Mặc dù việc sửa code để vượt qua bài kiểm thử đôi khi được gọi là ['refactoring'][refactoring], quá trình này chỉ thực sự là 'refactoring' nếu nó _cải thiện thiết kế của code_.
Chỉ debug đơn thuần mà không cải thiện thiết kế chương trình thì không phải là refactoring.

Dưới đây là ví dụ về debug mà không refactoring:

```python
# A function intended to return x added to y.
# x and y are bad parameter names, but we ignore that for now.
def add(x, y):
    # used multiply operator by mistake. It fails the tests.
    return x * y

# Function corrected. It passes the tests. It has been debugged, but not refactored.
def add(x, y):
    return x + y
```


Dưới đây là ví dụ về refactoring, sau đó mới debug:

```python

# Function name and parameter names are modified to something more meaningful. This is refactoring.
def lot_inventory(old_cars, new_cars):
    # Introduced multiply operator by mistake. It fails the tests. This is why we test.
    return old_cars * new_cars

# Function corrected. It passes the tests. This is debugging.
def lot_inventory(old_cars, new_cars):
    return old_cars + new_cars

```

<a id="tdd-and-python-on-exercism"></a>
## TDD và Python trên Exercism

Nhánh Python của Exercism áp dụng phương pháp TDD trong các bài tập.
Khác với TDD 'cổ điển', các bài kiểm thử ở đây đã được viết sẵn.
Với các bài tập thực hành (*practice exercises*), học viên có thể xem các bài kiểm thử ngay trên giao diện UI để hiểu rõ hơn những gì cần thiết cho một lời giải hợp lệ:

![Phần tiêu đề bài tập với tab 'tests' đang được chọn](img/exercise_header_with_tests.png)

Học viên cũng có thể được cung cấp một bộ khung lời giải (*solution stub*).


<a id="troubleshooting-a-failed-test-on-exercism-in-the-web-editor"></a>
## Xử lý bài kiểm thử thất bại trên trình soạn thảo web của Exercism

Khi một hoặc nhiều bài kiểm thử thất bại với lời giải Python, các nhiệm vụ (*task*) hoặc bài kiểm thử tương ứng sẽ được liệt kê.
Khu vực của bài kiểm thử thất bại đầu tiên sẽ được mở rộng và tiêu đề của nó trông như sau:

![Tab 'results' trong trình soạn thảo trực tuyến, với mục '14 tests passed' thu gọn và mục '6 tests failed' mở rộng. Chi tiết bài kiểm thử thất bại đầu tiên đang được mở.](img/ui_test_failures.png)

`MatchingBrackets` cho biết tên bài tập và `paired square brackets` cho biết bài kiểm thử bị lỗi.
Nhấp vào biểu tượng `⌄` sẽ thu gọn bài kiểm thử để chúng ta xem các bài khác, nhưng hiện tại hãy tập trung vào bài kiểm thử này.

Dữ liệu đầu vào và kết quả kỳ vọng có thể hiển thị trong phần code (_điều này phổ biến hơn ở các bài tập học khái niệm_).
Ở phía dưới, trong mục `Test Failure`, lý do cụ thể khiến bài kiểm thử thất bại sẽ được hiển thị.
Với một bài tập thực hành, thông báo sẽ trông như sau:

```
AssertionError: False != True
```

Trong trường hợp cụ thể này, nó cho biết giá trị trả về `False` không bằng giá trị kỳ vọng `True`.
Lời giải đã không phát hiện được rằng "[]" là một cặp ngoặc khớp nhau.

Nếu nhìn vào code lời giải cho `is_paired`, chúng ta sẽ thấy dấu ngoặc "[" bị thiếu khỏi `bracket_map`:

```python
def is_paired(input_string):
    bracket_map = {"]": "", "}": "{", ")": "("} # <-- "[" is missing here
    tracking = []

    for element in input_string:
        if element in bracket_map.values():
            tracking.append(element)
        if element in bracket_map:
            if not tracking or (tracking.pop() != bracket_map[element]):
                return False
    return True if not tracking else False
```

Nếu thay chuỗi rỗng trong `bracket_map` bằng "[" rồi chạy lại bài kiểm thử, các bài kiểm thử cho `Test 1` sẽ đạt.
Nếu vẫn còn một hoặc nhiều bài kiểm thử thất bại, hãy lặp lại quy trình trên với từng bài lỗi cho đến khi tất cả đều đạt.

<a id="learning-exercise-differences"></a>
### Điểm khác biệt ở bài tập học khái niệm (Learning Exercises)

Các bài tập học khái niệm (_còn gọi là concept exercises hoặc syllabus tree exercises_) không hiển thị bài kiểm thử trong trình soạn thảo và chúng nhóm các bài kiểm thử theo _task_.
Lỗi kiểm thử sẽ trông như sau:


![Tab 'results' trong trình soạn thảo trực tuyến, với nhiệm vụ đầu tiên đã đạt đang thu gọn và nhiệm vụ thứ hai bị lỗi đang mở rộng. Chi tiết bài kiểm thử lỗi đầu tiên trong nhiệm vụ thứ hai đang được mở.](img/concept_exercise_test_failure.png)


Lưu ý rằng _task_ chứa bài kiểm thử thất bại sẽ được tô sáng và mở sẵn.
Bên dưới, các bài kiểm thử đã đạt và thất bại của nhiệm vụ đó được liệt kê, với bài thất bại đầu tiên được mở ra.

`Task 2 Determine the Power output range` là nhiệm vụ, `MeltdownMitigation` là bài tập và `reactor efficiency [variation #1]` là bài kiểm thử.
Nhấp vào dấu `-` sẽ thu gọn nhiệm vụ và nhấp vào `⌄` sẽ thu gọn bài kiểm thử.

Tại đây, mục `code run` liệt kê toàn bộ dữ liệu kiểm thử cho mọi biến thể, cũng như đoạn code kiểm thử chạy với lời giải.
Mục `Test Failure` ghi rõ lý do cụ thể khiến bài kiểm thử thất bại.
Lưu ý rằng thông báo này chi tiết hơn so với các lỗi trong bài tập thực hành:


![AssertionError: 'black' != 'green': Gọi reactor_efficiency(10, 1000, 10000). Hàm trả về black, nhưng bài kiểm thử kỳ vọng green.](img/concept_test_failure_message.png)

Việc debug diễn ra tương tự như ở bài tập thực hành.
Ở đây, có một giá trị không chính xác trong hàm `reactor_efficiency`:

```python
def reactor_efficiency(voltage, current, theoretical_max_power):
    """Đánh giá vùng hiệu suất của lò phản ứng."""
    
    generated_power = voltage * current
    percentage_range = (generated_power / theoretical_max_power) * 100

    if 80 <= percentage_range <= 90: # <-- this is 90, but should be 100
        return 'green'
    if 60 <= percentage_range < 80:
        return 'orange'
    if 30 <= percentage_range < 60:
        return 'red'

    return 'black'
```

Đổi dòng `if 80 <= percentage_range <= 90:` thành `if 80 <= percentage_range <= 100:` rồi chạy lại sẽ giúp vượt qua các bài kiểm thử và hoàn thành `Task 2`.


<a id="after-all-the-tests-pass"></a>
## Sau khi tất cả bài kiểm thử đều đạt

Chúc mừng bạn!
Tất cả bài kiểm thử đã đạt.
_Bước tiếp theo là gì?_
Bạn có thể xuất bản lời giải ngay lập tức.
Hoặc, giờ khi code đã chạy đúng, nếu bạn muốn tái cấu trúc vì bất kỳ lý do nào, bạn có thể sửa code và nộp một phiên bản (*iteration*) khác.
Nếu bạn nghĩ code có thể tốt hơn nhưng chưa biết _cách cải thiện_, bạn có thể yêu cầu hướng dẫn (*mentoring*) cho lời giải của mình.
Nếu có người hướng dẫn (*mentor*) sẵn sàng, họ có thể liên hệ và gợi ý các hướng tiếp cận hoặc kỹ thuật khác để bạn áp dụng.
Khi xuất bản lời giải, bạn có thể bật phần bình luận để các học viên khác có dịp góp ý hoặc đặt câu hỏi.


<a id="optimizing-for-performance"></a>
## Tối ưu hiệu năng

Mặc dù ["Tối ưu hoá sớm là gốc rễ của mọi điều xấu"][premature] (_được gán cho cả [Tony Hoare][Hoare] và [Donald Knuth][knuth]_), vẫn có những lúc lời giải _chạy đúng_ nhưng cần phải nhanh hơn.
Một trong những tình huống đó là khi lời giải vượt qua một số bài kiểm thử nhưng bị timeout ở các bài khác.

Biết chính xác một đoạn code chạy mất bao lâu có thể rất hữu ích.
Module [timeit][timeit] có thể dùng để đo thời gian thực thi của code xuống mức rất nhỏ.
Hàm `timeit` có thể nhận tối đa năm đối số (*argument*): `timeit.timeit(stmt='pass', setup='pass', timer=<default timer>, number=1000000, globals=None)`.
Để biết thông tin chi tiết về `timeit`, hãy xem [`timeit`: Python interface][timeit-python-interface] và [Mouse vs Python: How to time small pieces of Python code with timeit][python-library-timeit].

Dưới đây là ví dụ dùng `timeit` để đo xem mất bao lâu để xác định một câu có chứa đủ các nguyên âm tiếng Anh hay không:

```python
import timeit

# run one million times
loops = 1_000_000

# first positional argument is for stmt
# second positional argument is for setup
# third (named) argument is for number
print(timeit.timeit("""has_all_vowels('Another piggy digs up the truffles.')""",
                    """
VOWELS = 'AEIOU'

def has_all_vowels(sentence):
    return all(letter in sentence.casefold() for letter in VOWELS)
""", number=loops) / loops)
```

Chạy đoạn code này một triệu lần mất trung bình `4.965089999896008e-07` giây mỗi lần gọi (khoảng `497` nano giây mỗi lần gọi).

Ví dụ tiếp theo kiểm tra xem việc đưa lời gọi `casefold` ra ngoài list comprehension có tiết kiệm thời gian hay không:

```python
import timeit

loops = 1_000_000

print(timeit.timeit("""has_all_vowels('Another piggy digs up the truffles.')""",
                    """

VOWELS = 'AEIOU'

def has_all_vowels(sentence):
    sentence = sentence.casefold()
    return all(letter in sentence for letter in VOWELS)
""", number=loops) / loops)
```

Chạy đoạn code này một triệu lần mất trung bình `4.923898000270128e-07` giây mỗi lần gọi (khoảng `492` nano giây mỗi lần gọi).
Như vậy, việc đưa `casefold` ra ngoài list comprehension giúp tiết kiệm khoảng `5` nano giây mỗi lần gọi, tức là tổng cộng khoảng `5` mili giây cho một triệu lần gọi.

Bạn cũng có thể dùng [cProfile][cprofile] và [Tachyon][tachyon] để đo hiệu năng (*profile*) cho code; tuy nhiên, cProfile không chi tiết bằng vì chỉ đo xuống mức mili giây, còn Tachyon là bộ đo thống kê chỉ chụp mẫu định kỳ.

Cả hai đều không được khuyến nghị cho các đoạn code ngắn hoặc từng hàm nhỏ như `timeit`.

[Hoare]: https://en.wikipedia.org/wiki/Tony_Hoare
[Knuth]: https://en.wikipedia.org/wiki/Donald_Knuth
[TDD]: https://agilealliance.org/glossary/tdd
[cprofile]: https://machinelearningplus.com/python/cprofile-how-to-profile-your-python-code/
[premature]: https://softwareengineering.stackexchange.com/questions/80084/is-premature-optimization-really-the-root-of-all-evil/80092#80092
[python-library-timeit]: https://blog.pythonlibrary.org/2014/01/30/how-to-time-small-pieces-of-python-code-with-timeit/
[refactoring]: https://agilealliance.org/glossary/refactoring
[tachyon]: https://docs.python.org/3/library/profiling.sampling.html
[timeit-python-interface]: https://docs.python.org/3/library/timeit.html#python-interface
[timeit]: https://docs.python.org/3/library/timeit.html
[unit tests]: https://agilealliance.org/glossary/unit-test