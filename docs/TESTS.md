<a id="tests"></a>
# Kiểm thử (Tests)

Chúng tôi dùng [pytest][Getting Started Guide] làm trình chạy kiểm thử (*test runner*) trên website.
Bạn sẽ cần cài đặt `pytest` trên máy dev nếu muốn tải về và chạy các bài kiểm thử bài tập của nhánh Python cục bộ.
Bạn cũng nên cài đặt các plugin `pytest` sau:

- [pytest-cache][pytest-cache]

Chúng tôi cũng khuyến nghị dùng một công cụ linter cho code ([pylint][pylint] hoặc [ruff][ruff]), đây là công cụ phân tích code tĩnh rất hữu ích.
Bạn cũng có thể cân nhắc dùng bộ kiểm tra kiểu dữ liệu (*type checker*) như [`mypy`][mypy] hoặc [`ty`][ty], tuy nhiên chúng tôi khuyến nghị **không** nên dùng cả hai nếu bạn mới học Python và chưa quen với type hints.
Để thuận tiện, plugin [pytest-pylint][pytest-pylint] cho phép bạn chạy `pylint` thông qua `pytest` trên dòng lệnh, và [pytest-ruff][pytest-ruff] cũng làm tương tự với `ruff`.

Cấu hình linter đôi khi khá phức tạp, vì vậy [hướng dẫn này từ pylint.readthedocs.io][tutorial from pylint.readthedocs.io] có thể hữu ích để bắt đầu, cũng như bài tổng quan [Code Quality: Tools and Best Practices][Code Quality: Tools and Best Practices] từ Real Python.
[Hướng dẫn này từ Astral][ruff-tutorial] có thể giúp bạn bắt đầu với `ruff`.

<a id="installing-pytest"></a>
## Cài đặt pytest

Bạn có thể cài đặt và cập nhật `pytest` bằng tiện ích tích hợp sẵn của Python là [`pip`][pip].

Để có thêm mẹo hữu ích, Brett Cannon có một [hướng dẫn nhanh gọn về cách cài đặt package cho Python][quick-and-dirty], kèm theo phần giải thích rất hay về [lý do bạn nên dùng `python -m pip`][python-m-pip].
Để biết thêm về các đối số (*argument*) dòng lệnh của Python, hãy xem mục [dòng lệnh và môi trường][python command line] trong tài liệu Python.

**Lưu ý:** `python3` và `py` có thể là bí danh (*alias*) cho Python trên hệ thống của bạn hoặc không.
Vui lòng điều chỉnh các lệnh bên dưới cho phù hợp.
Để cài đặt `pytest` trong môi trường ảo (*virtual environment*), hãy đảm bảo môi trường **đã được kích hoạt** trước khi thực thi lệnh.
Nếu không, `pytest` sẽ được cài đặt ở phạm vi toàn cục.

#### Windows

```powershell
PS C:\Users\foobar> py -m pip install pytest pytest-cache pytest-pylint
Successfully installed pytest-9.2.0 ...
```

#### Linux / MacOS

```bash
$ python3 -m pip install pytest pytest-cache pytest-pylint
Successfully installed pytest-9.2.0 ...

```

Để kiểm tra việc cài đặt đã thành công chưa:

```bash
$ python3 -m pytest --version
pytest 9.2.0
```

<a id="running-the-tests"></a>
## Chạy các bài kiểm thử

Để chạy bài kiểm thử, hãy chuyển tới thư mục lưu bài tập bằng lệnh `cd` trong terminal (_thay `<exercise-folder-location>` bên dưới bằng đường dẫn của bạn_).

```bash
$ cd <exercise-folder-location>
```

<br>

~~~~exercism/note
 `<exercise-folder-location>` hoặc hầu hết nội dung nằm trong dấu ngoặc nhọn đều biểu thị một **_giá trị giữ chỗ_ (*placeholder value*)**.
Đường dẫn hoặc tên file thông thường phải được viết _không có_ dấu ngoặc nhọn.


Ví dụ: `/Users/janedoe/exercism/python/exercises/concept/chaitanas-colossal-coaster` (trên hệ thống *nix), `C:\Users\janedoe\exercism\python\exercises\practice\hello-world\` (trên Windows), `myFolder` hoặc `my_file.py`.
~~~~  

<br>


File bạn cần chạy thường có phần mở rộng kết thúc bằng `_test.py`.
File này chứa các bài kiểm thử cho lời giải bài tập, và cũng là các bài kiểm thử chạy trên website khi bạn tải lời giải lên.
Tiếp theo, chạy lệnh sau trong terminal, thay `<exercise_test.py>` bằng đường dẫn/tên file kiểm thử:

```bash
$ python3 -m pytest -o markers=task <exercise_test.py>
==================== 7 passed in 0.08s ====================
```

<a id="fixing-warnings"></a>
### Khắc phục cảnh báo (Warnings)

Nếu bạn không dùng `pytest -o markers=task` trong lệnh trên, bạn có thể gặp các cảnh báo `warnings` về "unknown markers" khi chạy bài kiểm thử dùng cú pháp _mới_ của chúng tôi.

Để tránh phải gõ `pytest -o markers=task` mỗi lần chạy kiểm thử, bạn có thể dùng file cấu hình `pytest.ini`, tải về từ thư mục gốc của nhánh Python: [pytest.ini][pytest.ini].

Bạn cũng có thể tự tạo file `pytest.ini` của riêng mình với nội dung sau:

```ini
[pytest]
markers =
    task: A concept exercise task.
```

Đặt file này ở thư mục _gốc_ hoặc thư mục _làm việc_ cho các bài tập Exercism sẽ đăng ký các marker và ngừng hiển thị cảnh báo.
Thông tin thêm về marker của pytest có trong tài liệu `pytest` về [đánh dấu hàm kiểm thử][marking test functions with attributes] và tài liệu `pytest` về [làm việc với marker tuỳ chỉnh][working with custom markers].

_Thông tin thêm về việc tuỳ chỉnh cấu hình pytest có trong tài liệu pytest về [định dạng file cấu hình][configuration file formats]._

<a id="test-failures"></a>
### Khi kiểm thử thất bại

Khi bài kiểm thử thất bại, `pytest` sẽ in nội dung của từng bài bị lỗi cùng với các giá trị `return` kỳ vọng và thực tế ra terminal.
Dưới đây là một ví dụ chung về bài kiểm thử thất bại:

```bash
$(my_venv) python3 -m pytest -o markers=task <exercise_test.py>

=================== FAILURES ====================
______________ name_of_failed_test ______________
# Test code inside of <exercise_test.py> that failed.
...
E   TypeOfError: ReturnedValue != ExpectedValue

exercise_test.py:<line_of_failed_test>: TypeOfError
============ short test summary info ============
FAILED exercise_test.py::ExerciseTest::name_of_failed_test
========== 1 failed, 2 passed in 0.13s ==========
```

<a id="extra-arguments"></a>
### Các đối số bổ sung

Nếu bạn muốn kiểm soát chi tiết hơn kết quả mà pytest in ra màn hình, dưới đây là một số đối số dòng lệnh hữu ích giúp cấu hình hành vi của nó.

<a id="return-all-details--v"></a>
#### Trả về toàn bộ chi tiết [`-v`]

Thêm cờ `-v` (_verbose_) sẽ trả về cả thông tin môi trường lẫn bản tóm tắt kiểm thử bên cạnh các lỗi thất bại:

```bash
$(my_venv)  python3 -m pytest -o markers=task -v exercises/<exercise_name>/<test_file_test.py>

======================================== test session starts ===========================================
platform macOS -- Python 3.15.2, pytest-9.2.0, -- /usr/local/envs/my_env/bin/python3
cachedir: .pytest_cache
metadata: {'Python': '3.15.2', 'Platform': 'macOS-15.1-arm64-arm-64bit', 'Packages': {'pytest': '9.2.0'}, 'Plugins': {'pylint': '4.1.5'}
rootdir: /Users/<user>/exercism/python, configfile: pytest.ini
plugins: pylint-4.1.5

collected 5 items

exercises/exercise-name/exercise_file_test.py::ExerciseNameTest::test_one FAILED                          [ 20%]
exercises/exercise-name/exercise_file_test.py::ExerciseNameTest::test_two FAILED
exercises/exercise-name/exercise_file_test.py::ExerciseNameTest::test_three PASSED                        [ 40%]
exercises/concept/exercise-name/exercise_file_test.py::ExerciseNameTest::test_four FAILED
exercises/concept/exercise-name/exercise_file_test.py::ExerciseNameTest::test_five PASSED                 [ 60%]
exercises/concept/exercise-name/exercise_file_test.py::ExerciseNameTest::test_six FAILED
exercises/concept/exercise-name/exercise_file_test.py::ExerciseNameTest::test_seven PASSED                [ 80%]
exercises/concept/exercise-name/exercise_file_test.py::ExerciseNameTest::test_eight FAILED
exercises/concept/exercise-name/exercise_file_test.py::ExerciseNameTest::test_nine PASSED                 [100%]

================================================ FAILURES ======================================================
# Failed tests are then individually printed out below

.......
```

<a id="stop-after-first-failure--x"></a>
#### Dừng sau lỗi đầu tiên [`-x`]

Dùng cờ `-x` sẽ chạy các bài kiểm thử như bình thường, nhưng dừng lại ngay khi gặp bài kiểm thử thất bại đầu tiên.
Điều này rất hữu ích khi bạn muốn debug từng nhiệm vụ hoặc từng bài lỗi một:

```bash
$(my_venv) python3 -m pytest -o markers=task -x exercises/<exercise_name>/<test_file_test.py>

=================== FAILURES ====================
_______________ example_test_foo ________________
...
...
============ short test summary info ============
FAILED example_test.py::ExampleTest::example_test_foo
!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!
========== 1 failed, 5 passed in 0.28s ==========
```

<a id="failed-tests-first---ff"></a>
#### Chạy bài thất bại trước [`--ff`]

Plugin `pytest-cache` ghi nhớ những bài kiểm thử đã thất bại ở lần chạy `pytest` trước, nên cờ `--ff` sẽ yêu cầu `pytest` chạy các bài đã thất bại đó **trước**, rồi mới tiếp tục các bài còn lại.
Điều này có thể giúp tăng tốc việc kiểm thử nếu bạn đang thực hiện nhiều bản sửa nhỏ quanh một nhiệm vụ hoặc một bộ đầu vào cụ thể.

```bash
$(my_venv) python3 -m pytest -o markers=task --ff <example_file_test.py>
==================== 7 passed in 503s ====================
```

<a id="recommended-workflow"></a>
### Quy trình khuyến nghị

Chúng tôi khuyến nghị dùng các lệnh sau để việc debug dễ dàng và (có thể) nhanh hơn:

Đầu tiên, chuyển thư mục làm việc sang thư mục của bài tập bạn muốn kiểm thử:

```bash
$(my_venv) cd <path_to_exercise>
```

Sau đó, chạy các bài kiểm thử cùng với các đối số đã giải thích trước đó là `-x` và `--ff`:

```bash
$(my_venv) python3 -m pytest -o markers=task -x --ff <example_file_test.py>
```

Lệnh này sẽ kiểm thử lời giải của bạn.
Khi `pytest` gặp một bài kiểm thử thất bại, chương trình sẽ dừng lại và cho bạn biết bài nào bị lỗi.
Khi bạn sửa xong và chạy lại, `pytest` sẽ chạy bài kiểm thử từng thất bại trước, sau đó tiếp tục các bài còn lại.

<a id="using-pdb-the-python-debugger-with-pytest"></a>
### Dùng PDB, trình gỡ lỗi Python, với pytest

Nếu bạn muốn "debug như dân chuyên nghiệp", bạn có thể thêm đối số `--pdb` sau lệnh `pytest` để mở [trình gỡ lỗi Python][pdb] tích hợp sẵn là `PDB`.

```bash
$(my_venv) python3 -m pytest -o markers=task -x --ff --pdb <example_file_test.py>
=============== 4 passed in 0.15s ===============
```

Khi một bài kiểm thử thất bại, việc mở `PDB` cho phép bạn đi từng bước qua code để xem scope hiện tại, cũng như kiểm tra giá trị các biến và chữ ký (*signature*) của các hàm khác nhau.
Chi tiết hơn về module `PDB` có thể xem trong [tài liệu Python về PDB][pdb].
Ngoài ra, [tài liệu pytest về PDB][pytest-pdb] và [hướng dẫn này từ Real Python][real-python-pdb] cũng cực kỳ hữu ích.

<a id="extending-your-ide"></a>
## Mở rộng IDE của bạn

Nếu bạn muốn bổ sung cho IDE các công cụ hỗ trợ kiểm thử và cải thiện code, hãy xem trang [công cụ][exercism-tools].
Ở đó chúng tôi giới thiệu nhiều IDE, trình soạn thảo và một số extension hữu ích cho việc lint và debug.

<a id="additional-information"></a>
## Thông tin bổ sung

<a id="adding-python-to-your-path"></a>
### Thêm Python vào PATH

**Lưu ý:** Nếu bạn đã cài Python trên Windows qua [PSF Installer][psf-installer], lệnh sẽ là `py` thay vì `python3`.

Gõ `python3 -m` mỗi lần muốn chạy một module có thể hơi phiền.
Để tránh điều này, bạn có thể thêm thư mục `Scripts` của bản cài đặt Python vào biến PATH của mình.
Nếu không biết bạn đã cài Python ở đâu, hãy chạy lệnh sau trong terminal:

```bash
$ python3 -c "import os, sys; print(os.path.dirname(sys.executable))"
<python_directory>
```

Thư mục _trả về_ là nơi phiên bản Python hiện đang kích hoạt được cài đặt; trong phần này nó được gọi là `<python_directory>`.

#### Windows

Nhấp vào nút `Windows Start`, tìm kiếm _Edit the system environment variables_ và nhấn Enter.
Tiếp theo, nhấn `Environment Variables...`:

![Nhấn nút Environment Variables ở góc dưới bên phải hộp thoại](https://raw.githubusercontent.com/exercism/python/main/docs/img/Windows-SystemProperties.png)

Sau đó tìm biến `Path` trong mục _User variables_, chọn nó và nhấp `Edit...`:

![Chọn biến path và nhấp nút edit ở cuối hộp thoại](https://raw.githubusercontent.com/exercism/python/main/docs/img/Windows-EnvironmentVariables.png)

Sau đó thêm một dòng mới như trong hình, thay `<python_directory>` bằng thư mục cài đặt Python của bạn:

![Thêm Python vào path](https://raw.githubusercontent.com/exercism/python/main/docs/img/Windows-AddPythonPath.png)

#### MacOS/Linux

Lệnh bên dưới sẽ hoạt động trên hầu hết các bản Linux và MacOS dùng shell `bash`.
Các lệnh có thể khác nhau tuỳ bản phân phối (*distro*) Linux và tuỳ bạn dùng shell `fish` hay `zsh`.
Hãy thay `<python_directory>` bằng kết quả của lệnh `python3 -c "import os, sys; print(os.path.dirname(sys.executable))"`.

```bash
export PATH="$PATH:<python_directory>"
```

[Code Quality: Tools and Best Practices]: https://realpython.com/python-code-quality/
[Getting Started Guide]: https://docs.pytest.org/en/stable/getting-started.html
[configuration file formats]: https://docs.pytest.org/en/stable/customize.html#configuration-file-formats
[marking test functions with attributes]: https://docs.pytest.org/en/stable/mark.html#raising-errors-on-unknown-marks
[pdb]: https://docs.python.org/3/library/pdb.html
[pip]: https://pip.pypa.io/en/stable/getting-started/
[psf-installer]: https://www.python.org/downloads/
[pylint]: https://pylint.pycqa.org/en/stable/user_guide/
[pytest-cache]: https://pythonhosted.org/pytest-cache/
[pytest-pdb]: https://docs.pytest.org/en/stable/how-to/failures.html#using-python-library-pdb-with-pytest
[pytest-pylint]: https://github.com/carsongee/pytest-pylint
[pytest.ini]: https://github.com/exercism/python/blob/main/pytest.ini
[python command line]: https://docs.python.org/3/using/cmdline.html
[python-m-pip]: https://snarky.ca/why-you-should-use-python-m-pip/
[quick-and-dirty]: https://snarky.ca/a-quick-and-dirty-guide-on-how-to-install-packages-for-python/
[real-python-pdb]: https://realpython.com/python-debugging-pdb/
[exercism-tools]: https://exercism.org/docs/tracks/python/tools
[tutorial from pylint.readthedocs.io]: https://pylint.readthedocs.io/en/stable/tutorial.html
[working with custom markers]: https://docs.pytest.org/en/stable/example/markers.html#working-with-custom-markers
[ruff]: https://docs.astral.sh/ruff/
[pytest-ruff]: https://pypi.org/project/pytest-ruff/
[ruff-tutorial]: https://docs.astral.sh/ruff/tutorial/
[mypy]: https://mypy-lang.org/
[ty]: https://docs.astral.sh/ty/