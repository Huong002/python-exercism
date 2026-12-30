# Giới thiệu

Đệ quy (*recursion*) là cách thực thi lặp lại đoạn code bên trong một hàm thông qua việc hàm đó tự gọi chính nó.
Các hàm tự gọi chính nó được gọi là hàm _đệ quy_.
Đệ quy có thể được xem như một cách khác để lặp (*loop/iterate*).
Và giống như vòng lặp, một biểu thức (*expression*) Boolean hoặc phép kiểm tra `True`/`False` được dùng để xác định khi nào cần dừng việc thực thi đệ quy.

_Khác với_ vòng lặp, đệ quy không có điều kiện dừng trong Python không thể chạy vô hạn.
Các giá trị được dùng trong mỗi lần gọi hàm đều được đặt vào một frame riêng trên stack của trình thông dịch (*interpreter*) Python.
Nếu tổng số lần gọi hàm chiếm nhiều không gian hơn sức chứa của stack, chương trình sẽ gặp lỗi.

## Cài đặt bằng vòng lặp so với đệ quy

Vòng lặp và đệ quy có thể _cảm giác_ giống nhau vì cả hai đều mang tính lặp.
Tuy nhiên, chúng _trông_ khác nhau cả ở mức code lẫn mức cài đặt.
Vòng lặp có thể diễn ra trong cùng một frame trên [call stack][what-is-the-call-stack].
Điều này thường được quản lý bằng cách cập nhật giá trị của một hoặc nhiều biến để duy trì trạng thái dần dần qua từng lượt lặp.
Đây là cách cài đặt hiệu quả, nhưng khi nhìn vào code thì có thể hơi rối.

Thay vì cập nhật _trạng thái biến_, đệ quy có thể truyền trực tiếp các _giá trị đã cập nhật_ làm đối số (*argument*) cho lần gọi (lượt lặp) tiếp theo của chính hàm đó.
Cách này giúp phần thân hàm gọn gàng hơn và có thể làm rõ mỗi bước cập nhật diễn ra như thế nào.
Tuy nhiên, đây cũng là cách cài đặt kém hiệu quả hơn, vì mỗi lần gọi lại chính hàm đó đều thêm một frame mới vào stack.

## Đệ quy: Tại sao nên và tại sao không?

Nếu có rủi ro gây lỗi stack hoặc tràn stack, tại sao vẫn có người dùng chiến lược đệ quy để giải bài toán?
_Khả năng đọc hiểu, khả năng truy vết và tính rõ ràng về chủ đích._
Có thể có những tình huống mà một lời giải dễ đọc hơn và/hoặc dễ suy luận hơn khi diễn đạt bằng đệ quy thay vì bằng vòng lặp.
Cũng có thể có các ràng buộc của chương trình liên quan đến việc sử dụng/thay đổi dữ liệu, quản lý độ phức tạp, uỷ quyền trách nhiệm hoặc tổ chức khối lượng công việc.

Những bài toán phù hợp với đệ quy bao gồm các bài toán phức tạp nhưng lặp đi lặp lại và nhỏ dần theo thời gian, đặc biệt là các thuật toán [chia để trị][divide and conquer] và thuật toán [tích luỹ][cumulative].
Tuy nhiên, do giới hạn của Python về số lượng frame được phép trên stack, không phải bài toán nào cũng hưởng lợi từ chiến lược đệ quy hoàn toàn.
Các bài toán ít phù hợp tự nhiên với đệ quy hơn bao gồm những bài có trạng thái ổn định nhưng cần lặp một số chu kỳ nhất định, các bài toán cần thực thi bất đồng bộ (*asynchronous*) và những tình huống đòi hỏi số lượt lặp rất lớn.

## Chiến lược vòng lặp so với đệ quy: Nỗi lo của Indira

Indira được tự động chuyển khoản tiền trợ cấp an sinh xã hội hàng tháng vào tài khoản ngân hàng vào **_thứ Tư thứ hai_** của mỗi tháng.
Indira lo lắng về việc cân đối sổ séc của mình.
Bà sợ sẽ viết séc trước khi tiền kịp vào tài khoản.
Bà nhờ cháu gái Adya đưa cho mình danh sách các ngày tiền sẽ xuất hiện trong tài khoản.

Adya, người mới học lập trình Python, viết một chương trình dựa trên ý tưởng đầu tiên của mình.
Cô muốn trả về một `list` chứa các ngày nhận tiền để có thể in ra.
Cô muốn viết một hàm hoạt động được cho _bất kỳ năm nào_.
Phòng khi lịch thay đổi (_hoặc phòng khi người thân khác muốn Adya tính giúp lịch nhận tiền của họ_), cô quyết định hàm cần nhận thêm một tham số (*parameter*) cho _thứ trong tuần_.
Cuối cùng, Adya quyết định hàm cần một tham số cho biết đó là _ngày thứ ấy lần thứ mấy_ trong tháng: lần thứ nhất, lần thứ hai, v.v.
Cho tất cả các yêu cầu này, cô quyết định dùng lớp `date` được import từ `datetime`.
Kết hợp tất cả lại, Adya viết ra:

```python
from datetime import date


def paydates_for_year(year, weekday, ordinal):
    """Trả về một list gồm các ngày khớp với thứ trong tuần đã cho.
    
    Arguments:
        year (int): Năm (ví dụ: 2022).
        weekday (int): Số thứ tự ngày trong tuần (ví dụ: 3 cho Thứ Tư).
        ordinal (int): Lần xuất hiện thứ mấy của thứ đó trong tháng (ví dụ: 2 cho lần thứ hai).
    
    Returns:
        output (list): Các ngày khớp với thứ trong tuần đã cho.
    """
    
    output = []

    for month in range(1, 13):
        for day_num in range(1, 8):
            if date(year, month, day_num).isoweekday() == weekday:
                output.append(date(year, month, day_num + (ordinal - 1) * 7))
                break
    return output

# find the second Wednesday of the month for all the months in 2022
print(paydates_for_year(2022, 3, 2))
```

Phiên bản đầu tiên này chạy đúng, nhưng Adya tự hỏi liệu cô có thể tái cấu trúc (*refactor*) code để dùng ít dòng hơn và bớt vòng lặp lồng nhau hay không.
Cô cũng đọc được rằng nên hạn chế việc thay đổi trạng thái (*mutating state*), nên cô muốn xem liệu có thể tránh thay đổi một số biến như `output`, `month`, và `day_num` hay không.

Cô cũng biết về đệ quy, và nghĩ xem mình có thể đổi chương trình sang cách tiếp cận đệ quy như thế nào.
Các biến được tạo ra và thay đổi trong hàm vòng lặp có thể được truyền vào dưới dạng đối số.
Thay vì thay đổi các biến _bên trong_ hàm, cô có thể truyền _giá trị đã cập nhật làm đối số_ cho lần gọi hàm tiếp theo.
Với ý định đó, cô đi đến cách tiếp cận đệ quy sau:

```python
from datetime import date


def paydates_for_year_rec(year, weekday, ordinal, month, day_num, output):
    """Trả về một list gồm các ngày khớp với thứ trong tuần đã cho
    
    Arguments:
        year (int): Năm (ví dụ: 2022).
        weekday (int): Số thứ tự ngày trong tuần (ví dụ: 3 cho Thứ Tư).
        ordinal (int): Lần xuất hiện thứ mấy của thứ đó trong tháng (ví dụ: 2 cho lần thứ hai).
        month (int): Số thứ tự của tháng đang được xử lý.
        day_num (int): Số thứ tự của ngày trong tháng đang được xử lý.
    
    Returns:
        output (list): Các ngày khớp với thứ trong tuần đã cho.
    """
    
    if month == 13:
        return output
        
    if date(year, month, day_num).isoweekday() == weekday:
        return paydates_for_year_rec(
                 year, weekday, ordinal, month + 1, 1, output
                 + [date(year, month, day_num + (ordinal - 1) * 7)]
                 )
    
    return paydates_for_year_rec(year, weekday, ordinal, month, day_num + 1, output)

# find the second Wednesday of the month for all the months in 2022
print(paydates_for_year_rec(2022, 3, 2, 1, 1, []))
```

Adya rất vui vì không còn vòng lặp lồng nhau, không còn trạng thái bị thay đổi và code ngắn đi 2 dòng!

Cô hơi lo rằng cách tiếp cận đệ quy dùng nhiều bước hơn cách dùng vòng lặp, nên kém "hiệu năng" hơn.
Nhưng việc viết lại bài toán bằng đệ quy chắc chắn đã giúp cô xử lý được vòng lặp lồng nhau khó nhìn (_một nguy cơ về hiệu năng_), việc thay đổi trạng thái quá nhiều và sự rối rắm quanh logic điều kiện phức tạp.
Nó cũng tạo cảm giác "dễ đọc" hơn — cô chắc rằng khi quay lại đọc đoạn code này sau một thời gian nghỉ, cô sẽ đọc lướt và nhớ ra nó làm gì dễ dàng hơn.

Trong tương lai, Adya có thể thử giải quyết các bài toán bằng đệ quy trước.
Cô có thể thấy dễ hơn khi ban đầu đi qua bài toán theo các bước rõ ràng, khi việc lồng nhau, thay đổi trạng thái và độ phức tạp được giảm thiểu.
Sau khi đã nắm rõ logic cơ bản, cô có thể tập trung tối ưu các bước đệ quy ban đầu thành cách tiếp cận vòng lặp có hiệu năng tốt hơn.

Thậm chí sau này, khi học về [concept:python/tuples](), Adya có thể cân nhắc các cách "tối ưu hoá" xa hơn, chẳng hạn dùng một [`list comprehension`][list-comprehension] cùng với [`Calendar.itermonthdates`][itermonthdates], hoặc [ghi nhớ (*memoizing*)][memoization] một số giá trị nhất định.


## Biến thể đệ quy: Lời gọi đuôi (Tail Call)

Lời gọi đuôi (*tail call*) là khi câu lệnh (*statement*) cuối cùng của một hàm chỉ gọi chính nó và không làm thêm gì khác.
Ví dụ sau đây không phải là lời gọi đuôi, vì hàm cộng thêm 1 vào kết quả của việc tự gọi chính nó:

```python
def print_increment(step, max_value):
    if step > max_value:
        return 1
    print(f'The step is {step}')
    return 1 + print_increment(step + 1, max_value)


def main():
    retval = print_increment(1, 2)
    print(f'retval is {retval} after recursion')

if __name__ == "__main__":
    main()

```

Đoạn code này sẽ in ra:

```
The step is 1
The step is 2
retval is 3 after recursion
```

Để tái cấu trúc nó thành lời gọi đuôi, hãy biến `retval` thành một tham số của `print_increment`.

```python
def print_increment(step, max_value, retval):
    if step > max_value:
        return retval
    print(f'The step is {step}')
    return print_increment(step + 1, max_value, retval + 1)


def main():
    retval = print_increment(1, 2, 1)
    print(f'retval is {retval} after recursion')

if __name__ == "__main__":
    main()

```

Bạn có thể thấy lời gọi đuôi thậm chí còn dễ suy luận hơn một lời gọi đệ quy không phải là lời gọi đuôi.
Tuy nhiên, khi dùng đệ quy, điều quan trọng là luôn biết chắc sẽ không có quá nhiều lượt lặp đến mức làm tràn stack.

## Giới hạn đệ quy trong Python

Một số ngôn ngữ có thể tối ưu hoá lời gọi đuôi sao cho mỗi lời gọi đệ quy tái sử dụng [stack frame][stack-frame] của lần gọi hàm đầu tiên (_tương tự cách một vòng lặp tái sử dụng frame_), thay vì thêm một frame mới vào stack.
Python không phải là một trong những ngôn ngữ đó.
Để phòng tránh tràn stack, Python có một giới hạn đệ quy mặc định là một nghìn frame.
Một ngoại lệ (*exception*) [RecursionError][RecursionError] sẽ được phát sinh khi trình thông dịch phát hiện đã vượt quá giới hạn đệ quy.
Bạn có thể dùng method [sys.setrecursionlimit][sys.setrecursionlimit] để tăng giới hạn đệ quy, nhưng làm vậy có nguy cơ gây lỗi phân đoạn (*segmentation fault*) tại runtime khiến chương trình bị sập, và có thể ảnh hưởng đến cả hệ điều hành.

## Tài nguyên

Để tìm hiểu thêm về việc sử dụng đệ quy trong Python, bạn có thể bắt đầu với:
- [python-programming: recursion][python-programming: recursion]
- [Real Python: python-recursion][Real Python: python-recursion]
- [Real Python: python-thinking-recursively][Real Python: python-thinking-recursively]


[Real Python: python-recursion]: https://realpython.com/python-recursion/
[Real Python: python-thinking-recursively]: https://realpython.com/python-thinking-recursively/
[RecursionError]: https://docs.python.org/3.8/library/exceptions.html#RecursionError
[cumulative]: https://www.geeksforgeeks.org/sum-of-natural-numbers-using-recursion/
[divide and conquer]: https://afteracademy.com/blog/divide-and-conquer-approach-in-programming
[itermonthdates]: https://docs.python.org/3/library/calendar.html#calendar.Calendar.itermonthdates
[list-comprehension]: https://treyhunner.com/2015/12/python-list-comprehensions-now-in-color/
[memoization]: https://dbader.org/blog/python-memoization
[python-programming: recursion]: https://www.programiz.com/python-programming/recursion
[stack-frame]: https://shanechang.com/p/python-frames-systems-programming-connection/
[sys.setrecursionlimit]:  https://docs.python.org/3.8/library/sys.html#sys.setrecursionlimit
[what-is-the-call-stack]: https://en.wikipedia.org/wiki/Call_stack
