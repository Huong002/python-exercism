# Giới thiệu về Python

[Python][python docs] là một ngôn ngữ lập trình [hướng đối tượng][object oriented programming] [có kiểu động và kiểu mạnh][dynamic typing in python].
Ngôn ngữ này sử dụng cả [duck typing][duck typing] và [gradual typing][gradual typing] (thông qua [type hints][type hints]).
Python hỗ trợ nhiều mô hình lập trình gồm cả mệnh lệnh (_hướng đối tượng, thủ tục_) và khai báo (_hướng hàm, đồng thời (*concurrent*)_).
Nhưng đừng hiểu lầm: dù hỗ trợ đầy đủ việc lập trình qua nhiều mô hình, [mọi thứ trong Python đều là đối tượng][everythings an object].


Python do Guido van Rossum sáng tạo và phát hành lần đầu năm 1991.
[Python Software Foundation][psf] quản lý và điều phối nguồn lực phát triển Python cùng CPython, đồng thời tiếp nhận các đề xuất thay đổi ngôn ngữ từ các [thành viên][psf membership] trong cộng đồng thông qua [Python Enhancement Proposals (PEPs)][peps].
Đây được xem là một ngôn ngữ rất tốt cho lập trình viên [bắt đầu hành trình][python for beginners], với cộng đồng thân thiện và nhiều tài nguyên cho người học ở mọi trình độ và mối quan tâm.


Python đặt trọng tâm lớn vào khả năng đọc code và (_tương tự Haskell_) sử dụng [thụt lề (*indentation*) có ý nghĩa][significant indentation] để xác định các định nghĩa hàm, method và lớp.
Code có thể được viết và thực thi từ dòng lệnh, trong phiên trình thông dịch (*interpreter*) tương tác, trong [JupyterLab][jupyter] (Jupyter Notebooks), hoặc trên rất nhiều [trình soạn thảo code và IDE][editors for python].

[Python được sử dụng rộng rãi][python is used extensively] trong tính toán khoa học, tài chính, trò chơi, mạng máy tính, phát triển internet và kết nối pipeline của các chương trình khác.


[The Zen of Python (PEP 20)][the zen of python] và [What is Pythonic?][what is pythonic] trình bày thêm các triết lý và góc nhìn về ngôn ngữ này.


Các bộ test và công cụ của lộ trình này hiện hỗ trợ `Python 3.10 - 3.13.7` (_tests_) và [`Python 3.13.7`][313-new-features] (_tooling_).
Học viên rất nên nâng cấp lên ít nhất `Python 3.10`, vì một số tính năng dùng trong lộ trình này có thể không được hỗ trợ ở các phiên bản cũ hơn.
Dù vậy, phần lớn bài tập vẫn hoạt động trên `Python 3.6+`, hoặc thậm chí các phiên bản cũ hơn.
Tuy nhiên, chúng tôi không đảm bảo hỗ trợ cho các phiên bản không nằm trong danh sách [Active Python Releases][active-python-releases].
Chúng tôi sẽ cố gắng ghi chú khi một tính năng chỉ khả dụng ở một phiên bản nhất định.


Tài liệu đầy đủ cho phiên bản Python đang dùng trong lộ trình (`3.13.x`) có thể xem tại [docs.python.org][python docs].

- [Python Tutorial][python tutorial]
- [Python Library Reference][python library reference]
- [Python Language Reference][python language reference]
- [Python HOW TOs][python how tos]
- [Python FAQs][python faqs]
- [Python Glossary of Terms][python glossary of terms]


[313-new-features]: https://docs.python.org/3/whatsnew/3.13.html
[active-python-releases]: https://devguide.python.org/versions/#full-chart
[duck typing]: https://en.wikipedia.org/wiki/Duck_typing
[dynamic typing in python]: https://stackoverflow.com/questions/11328920/is-python-strongly-typed
[editors for python]: https://djangostars.com/blog/python-ide/
[everythings an object]: https://docs.python.org/3/reference/datamodel.html
[gradual typing]: https://en.wikipedia.org/wiki/Gradual_typing
[jupyter]: http://jupyter.org
[object oriented programming]: https://en.wikipedia.org/wiki/Object-oriented_programming
[peps]: https://peps.python.org/
[psf membership]: https://www.python.org/psf/membership/
[psf]: https://www.python.org/psf-landing/
[python docs]: https://docs.python.org/3.13/
[python faqs]: https://docs.python.org/3.13/faq/index.html
[python for beginners]: https://www.python.org/about/gettingstarted/
[python glossary of terms]: https://docs.python.org/3/glossary.html
[python how tos]: https://docs.python.org/3.13/howto/index.html
[python is used extensively]: https://www.python.org/about/apps/
[python language reference]: https://docs.python.org/3.13/reference/index.html
[python library reference]: https://docs.python.org/3.13/library/index.html
[python tutorial]: https://docs.python.org/3.13/tutorial/index.html
[significant indentation]: https://docs.python.org/3.13/reference/lexical_analysis.html#indentation
[the zen of python]: https://www.python.org/dev/peps/pep-0020/
[type hints]: https://docs.python.org/3/library/typing.html
[what is pythonic]: https://blog.startifact.com/posts/what-is-pythonic/
