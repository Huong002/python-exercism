# Bổ sung hướng dẫn

~~~~exercism/note

Python không hỗ trợ tính đồng thời (*concurrency*) "thực sự" do [Global Interpreter Lock][GIL].
Mặc dù công việc xây dựng hỗ trợ [free-threading trong Python][free-threading] vẫn đang diễn ra, tính năng này hiện vẫn mang tính thử nghiệm.
Các giải pháp trong thư viện chuẩn (*standard library*) hiện tại như [multiprocessing][multiprocessing-module] và [threading][threading-module] rất khó triển khai với bộ công cụ hiện tại của track.


Do đó, yêu cầu về đồng thời đã được tạm gác lại trong bài tập này.
Các thao tác trên tài khoản diễn ra tuần tự trên một luồng duy nhất, và không có bài kiểm thử đồng thời hay "race condition" nào được chạy.


Nếu bạn muốn thử nghiệm với free-threading hoặc kiểm thử đồng thời, chúng tôi đề nghị bạn thực hiện [cục bộ trên máy][testing-locally].
Để được trợ giúp tải xuống và làm bài tập cục bộ, chúng tôi khuyên dùng [Exercism CLI][exercism-cli].

[exercism-cli]: https://exercism.org/cli-walkthrough
[free-threading]: https://docs.python.org/3/howto/free-threading-python.html
[GIL]: https://realpython.com/python-gil/
[multiprocessing-module]: https://docs.python.org/3/library/multiprocessing.html#sharing-state-between-processes
[testing-locally]: https://exercism.org/docs/tracks/python/tests
[threading-module]: https://docs.python.org/3/library/threading.html#module-threading
~~~~

<br>

## Thông báo ngoại lệ

Đôi khi bạn cần [ném ra một ngoại lệ](https://docs.python.org/3/tutorial/errors.html#raising-exceptions) (*exception*).
Khi làm vậy, bạn nên luôn kèm theo một **thông báo lỗi có ý nghĩa** để chỉ rõ nguyên nhân gây lỗi.
Điều này giúp mã nguồn dễ đọc hơn và hỗ trợ đáng kể việc debug.
Với những tình huống bạn biết nguồn lỗi thuộc một kiểu cụ thể, bạn có thể chọn ném ra một trong các [kiểu lỗi tích hợp sẵn](https://docs.python.org/3/library/exceptions.html#base-classes), nhưng vẫn nên kèm theo một thông báo có ý nghĩa.

Bài tập này yêu cầu bạn sử dụng [câu lệnh raise](https://docs.python.org/3/reference/simple_stmts.html#the-raise-statement) để "ném" ra một `ValueError` khi tài khoản đang mở hoặc chưa mở, hoặc khi số tiền rút/nạp không hợp lệ.
Các bài kiểm thử chỉ vượt qua nếu bạn vừa `raise` `exception` vừa kèm theo một thông báo lỗi.

Để ném ra `ValueError` kèm thông báo, hãy viết thông báo đó làm đối số (*argument*) cho kiểu `exception`:


```python
# account is not open
raise ValueError('account not open')

# account is already open
raise ValueError('account already open')

# incorrect withdrawal/deposit amount
raise ValueError('amount must be greater than 0')

# withdrawal is too big
raise ValueError('amount must be less than balance')
```
