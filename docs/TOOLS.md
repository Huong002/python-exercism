# Công cụ


~~~~exercism/note

Đây là tập hợp các công cụ phổ biến trong cộng đồng của chúng ta.
Danh sách này không mang tính bắt buộc hay bao quát toàn bộ.
Chúng ta cho rằng những công cụ này làm tốt nhiệm vụ của chúng, nhưng chắc chắn vẫn còn nhiều công cụ khác cũng rất tốt.
Nếu bạn có đề xuất về trình soạn thảo, IDE, công cụ hoặc plugin nào, chúng tôi khuyến khích bạn thêm nó vào tài liệu này.
Bạn có thể đề xuất thay đổi bằng cách mở một chủ đề trên [diễn đàn][forum] của chúng ta.

[forum]: https://forum.exercism.org
~~~~

---

- [Môi trường](#virtual-environments)
  - [Venv](#creating-a-virtual-environment-with-venv)
  - [Conda](#creating-a-virtual-environment-using-conda)
  - [uv](#uv)
  - [Virtual Environment Wrapper](#virtual-environment-wrapper)
- [Trình soạn thảo và IDE](#editors-and-ides)
  - [Visual Studio Code](#visual-studio-code)
    - [Python for Visual Studio Code](#python-for-vs-code)
  - [PyCharm](#pycharm)
  - [Spyder IDE](#spyder-ide)
  - [Emacs](#emacs)
  - [Vim](#vim)
  - [SpaceMacs](#spacemacs)
  - [Sublime Text](#sublime-text)

---


Trước khi bắt đầu khám phá, hãy đảm bảo bạn đã cài đặt phiên bản Python mới.
Nền tảng web của Exercism hiện hỗ trợ `Python 3.11 - 3.15.2` (_bài tập và bài kiểm thử_) và `Python 3.15.2` (_công cụ hỗ trợ_).
Trình chạy kiểm thử trực tuyến của chúng tôi hiện dùng `pytest 9.2.0`.
Trình phân tích trực tuyến của chúng tôi dùng `pylint 4.1.5`.
Nếu dùng phiên bản `Python`, `pytest`, hoặc `pylint` khác trên máy cá nhân, bạn có thể nhận được kết quả khác với trên website.
Để biết thêm thông tin, hãy tham khảo [Cài đặt Python trên máy cá nhân][Installing Python locally].

<br>

## <a name="virtual-environments"></a>Môi trường ảo

Môi trường ảo Python cung cấp cơ chế cô lập runtime và package một cách gọn nhẹ.
Chúng giúp bạn tổ chức dự án bằng cách gom các package Python bạn cài đặt vào chung một thư mục môi trường cụ thể.
Các môi trường khác nhau có thể chứa những phiên bản runtime Python khác nhau cùng với các thư viện phụ thuộc của từng dự án.
Điều này giúp tránh bug và xung đột tương thích khi bạn nâng cấp một thư viện cho dự án này nhưng lại làm hỏng dependency của dự án khác.

Hiện nay có rất nhiều công cụ *môi trường ảo* và *tương tự môi trường ảo*, cùng với xu hướng ngày càng phổ biến là dùng [metadata trực tiếp trong script][PEP723], [dev container][dev containers], hoặc [docker][docker] thay cho môi trường ảo.
Bạn nên thử nghiệm nhiều cách tiếp cận khác nhau để tìm ra hướng phù hợp với phong cách phát triển và nhu cầu dự án của mình.
Đừng cho rằng các cách ở đây phù hợp với mọi trường hợp hoặc là những lựa chọn duy nhất.
Để xem tổng quan hơn về các công cụ chưa được đề cập tại đây, hãy đọc [bài viết blog này của Bas Nijholt][bas nihholt] và tiếp tục tìm hiểu.


Chúng ta sẽ đề cập đến ba công cụ *môi trường ảo* chính gồm [`venv`][venv] trong thư viện chuẩn (*standard library*) của Python, [`conda env`][condaenv] của bên thứ ba dùng trình quản lý package [`conda`][conda] và (_thường kèm_) bản phân phối Anaconda Python, cùng [`uv`][uv] của bên thứ ba dùng để thay thế `pip` + `venv`.
Cả ba công cụ này đều khá dễ cài đặt và sử dụng.

Ngoài ra, [`PyEnv`][pyenv], [`Poetry`][poetry], và [virtualenvwrapper][virtualenvwrapper] cũng là các công cụ hữu ích để quản lý nhiều phiên bản Python và nhiều môi trường Python trên cùng một máy.

<br>

### <a name="creating-a-virtual-environment-with-venv"></a>Tạo môi trường ảo bằng `venv`

Để tạo môi trường ảo bằng `venv`, hãy `cd` đến thư mục bạn muốn lưu các môi trường của mình.
Đây nên là thư mục **tách biệt với** mã nguồn dự án và **không** được đưa vào hệ thống quản lý phiên bản.
Tiếp theo, chạy lệnh `venv` kèm tên thư mục bạn muốn dùng để lưu **môi trường** cụ thể này.
Quy ước phổ biến là đặt tên thư mục theo dạng `<project-name-here>_venv`:

#### Windows

```powershell
PS C:\Users\foobar> py -m venv {name_of_virtualenv}
```
Để kích hoạt môi trường ảo, chạy lệnh sau:

```powershell
PS> .\{name_of_virtual_env}\Scripts\activate.bat
(venv) PS> _
```

<br>

#### Linux/MacOS

```bash
$ python3 -m venv {name_of_virtualenv}
created virtual environment ... in 8568ms
```

Để kích hoạt môi trường ảo, chạy lệnh sau:

```bash
$ source {name_of_virtual_env}/bin/activate
(venv) $ _
```

Sau khi kích hoạt `venv`, bạn có thể chạy các lệnh `pip` để cài package "bên trong" môi trường đó.
Các package đã cài sẽ gắn với phiên bản Python của `venv` và nằm bên trong `{name_of_virtual_env}/lib`.

Để _huỷ kích hoạt_ môi trường ảo, bạn có thể gọi script `deactivate` nằm cùng thư mục với `activate`.

<br>

### <a name="creating-a-virtual-environment-using-conda"></a>Tạo môi trường ảo bằng `conda`

*Bạn có thể cài phiên bản `conda` mới nhất thông qua [miniconda][miniconda].*
Bản [cheatsheet `conda`][conda-cheatsheet] này rất hữu ích, cũng như [tài liệu `conda`][conda-docs].

Ban đầu được tạo ra như một trình quản lý package Python cho bản phân phối phổ biến [`Anaconda distribution`][anaconda] hướng tới "Python khoa học", `conda` sau đó đã được tổng quát hoá và mở rộng.
Môi trường conda khá giống `venv`, nhưng điểm khác biệt chính là conda có thể tạo môi trường ảo và cài package cho nhiều ngôn ngữ lập trình khác ngoài Python.

Các ngôn ngữ được conda hỗ trợ bao gồm `R`, `JavaScript`, `Ruby`, `Fortran`, `C/C++`, `Scala`, `Java`, và nhiều ngôn ngữ khác.
Để so sánh các lệnh giữa conda và venv, xem [bảng tham chiếu lệnh][conda command ref] của conda.

<br>

#### MacOS/Linux

Để tạo môi trường `conda`, hãy nhập lệnh sau, thay `{name of environment}` bằng tên bạn chọn và `python={version}` bằng phiên bản Python mong muốn.
Bạn cũng có thể thêm các package muốn cài vào bên trong môi trường ở cuối lệnh:

```bash
$ conda create --name {name of environment} python={version} "pytest>9.0" pylint
...

## Package Plan ##

  environment location: /usr/local/anaconda3/envs/test_env

  added / updated specs:
    - pylint
    - pytest[version='>9.0']
    - python=3.15.2


The following packages will be downloaded:

    package                    |            build
    ---------------------------|-----------------
    astroid-4.4.1             |  py315h2ec42d9_0           364 KB  conda-forge
    dill-0.4.1                 |     pyhd8ed1ab_0          62 KB  conda-forge
    ....
    additional packages here
    ....
    ------------------------------------------------------------
                                           Total:        21.8 MB

Proceed ([y]/n)? y

Preparing transaction: done
Verifying transaction: done
Executing transaction: done
#
# To activate this environment, use
#
#     $ conda activate test_env
#
# To deactivate an active environment, use
#
#     $ conda deactivate
```

<br>

#### Windows

Việc tạo môi trường `conda` trên Windows sử dụng các lệnh tương tự như trên Linux/MacOS.
Tuy nhiên, bạn nên dùng Anaconda `cmd` hoặc `powershell` prompt thay vì thêm `conda` vào đường dẫn hệ thống (PATH):

```powershell
(base) PS C:\Users\foobar> conda create --name {name_of_environment} python={version} "pytest>6" pylint
...

Collecting package metadata (current_repodata.json): done
Solving environment: done

## Package Plan ##

  environment location: C:\ProgramData\Anaconda3\envs\test_env

  added / updated specs:
    - pylint
    - pytest[version='>9.0']
    - python=3.15.2


The following packages will be downloaded:

    package                    |            build
    ---------------------------|-----------------
    astroid-4.4.1              |  py315h5588dad_0         364 KB  conda-forge
    attrs-21.4.0               |     pyhd8ed1ab_0          49 KB  conda-forge
    bzip2-1.0.8                |       h8ffe710_4         149 KB  conda-forge
    ...
    additional packages here
    ...
    ------------------------------------------------------------
                                           Total:        37.5 MB

Proceed ([y]/n)? y
...
Preparing transaction: done
Verifying transaction: done
Executing transaction: done
#
# To activate this environment, use
#
#     $ conda activate test_env
#
# To deactivate an active environment, use
#
#     $ conda deactivate
```

<br>

### <a name="uv">UV

Dưới đây là tài liệu về `uv` cho phần dự án: [Làm việc với dự án bằng uv][uv-working-on-projects]

`uv` là công cụ quản lý package và dự án Python của [Astral][astral], được viết bằng [Rust][rust programming language].
Công cụ này được thiết kế để thay thế `pip`, `venv`, `poetry`, và nhiều công cụ quản lý dependency/packaging Python khác.
Khác với `Conda` hay `Mamba`, `uv` chuyên biệt và tối ưu riêng cho Python.
Tuy nhiên, `uv` vẫn hỗ trợ build các extension module Python viết bằng ngôn ngữ khác như Fortran.
Astral cũng là đơn vị phát triển linter [Ruff][ruff] rất phổ biến và [TY][ty], trình kiểm tra kiểu tĩnh cho type hints trong Python, cả hai đều được viết bằng Rust.


Thay vì đi sâu vào chi tiết ở đây, [tài liệu UV][uv documentation] là nguồn tốt nhất để bạn xem hướng dẫn cài đặt và thiết lập.

### <a name="virtual-environment-wrapper">Virtual Environment wrapper

Tài liệu và bối cảnh: [virtualenvwrapper][virtualenvwrapper].

Package `virtualenvwrapper` hoạt động trên nền `venv` để quản lý toàn bộ môi trường ảo của bạn tại một nơi.
Bạn có thể tạo, sao chép, xoá và chuyển đổi giữa các môi trường bằng những lệnh giống Linux như `lsvirtualenv` (_để liệt kê môi trường_) và `mkvirtualenv` (_để tạo môi trường_).
Công cụ này cũng cho phép bổ sung các tiện ích quản lý khác thông qua phần mở rộng.
Bạn thậm chí có thể tự viết phần mở rộng riêng bằng cách làm theo [hướng dẫn này][venv wrapper tutorial].

<br>

### <a name="pyenv"></a>PyEnv

`pyenv` là bản fork dành cho Python của cặp công cụ phổ biến `rbenv`/`ruby-build`.
Về bản chất, đây là tập hợp các script và shim giúp bạn thiết lập phiên bản Python theo phạm vi toàn cục hoặc riêng cho từng người dùng.
Công cụ này tuân theo triết lý Unix: gọn nhẹ, không gây phiền và làm tốt đúng một việc.

Bạn có thể tìm thấy `pyenv` và tài liệu `pyenv` trên [GitHub][pyenv on github].


<br><br>


## <a name="editors-and-ides"></a>Trình soạn thảo và IDE
-----

<br>

### <a name="visual-studio-code"></a>Visual Studio Code

[Visual Studio Code (VS Code)][vscode] là trình soạn thảo mã nguồn miễn phí do Microsoft phát triển.
Công cụ này hỗ trợ rất tốt cho cả [môi trường ảo/conda][virtual environments in vscode] lẫn [`docker`][docker in vscode] (_thông qua [plugin docker][vs code docker plugin]_), đồng thời có thể mở rộng bằng nhiều plugin cho [kiểm thử][python testing in vscode], [linting][linting python in vscode], [định dạng mã nguồn][formatting python in vscode], và [phát triển web][python web dev in vscode].

#### <a name="python-for-vs-code"></a>Python for VS Code

_Extension-id: ms-python.python_

![Tiêu đề extension Python trên VS Code](https://raw.githubusercontent.com/exercism/python/main/docs/img/VSCode-EXT-Python-Header.png)

Extension Python của Microsoft là extension chính thức cho VS Code và rất được khuyến khích cài đặt.
Nó cung cấp nhiều tính năng gồm quản lý môi trường, quản lý kiểm thử, linting và debug.
Kể từ [phiên bản mới nhất][vs code python latest release], việc cài extension MS Python cũng sẽ tự động tải về [pylance][vs code pylance] (_một package phổ biến để lint và kiểm tra mã Python_), [Python Debugger][python-debugger], và [Python Environments][python-environments].
(Để làm việc với Jupyter Notebook, bạn cần cài thêm extension [Jupyter][vs code jupyter].)

- Bạn có thể xem hướng dẫn thiết lập [tại đây][python extension setup tutorial] và [tài liệu tham chiếu cài đặt][vs code python settings reference] cũng rất hữu ích.
- Thông tin về cách thiết lập phiên bản Python và làm việc với môi trường ảo có thể xem [tại đây][virtual environments in vscode].
- Thông tin về cách thiết lập và dùng unittest cũng như pytest trong VS Code có thể xem [tại đây][python testing in vscode].

<br>

### <a name="pycharm"></a>PyCharm

[PyCharm][pycharm download] là một `IDE` (_Integrated Development Environment_) do [JetBrains][jetbrains] xây dựng.
Nó được thiết kế chuyên cho Python và rất phổ biến trong giới lập trình viên chuyên nghiệp.
Tương tự VS Code, PyCharm có thể mở rộng bằng nhiều plugin, giao diện và formatter trả phí lẫn miễn phí.
Phiên bản trả phí còn hỗ trợ [phát triển Django][pycharm django dev], [phát triển với Docker][pycharm docker], và [tích hợp cơ sở dữ liệu][pycharm database tools].

- Thông tin về thiết lập phiên bản Python có trong tài liệu [cấu hình trình thông dịch (*interpreter*) Python][pycharm interpreter config] và [cấu hình môi trường ảo][pycharm config venv].

#### Pycharm và Pytest

  - Các bước thiết lập pytest với PyCharm có thể xem [tại đây][pycharm pytest docs].
  - PyCharm mặc định dùng `unittest`, nên bạn phải cài `pytest` vào đúng môi trường đang dùng với PyCharm (_xem tài liệu về trình thông dịch và môi trường ở trên_), sau đó trỏ PyCharm tới môi trường đó.
  - [Chạy kiểm thử][pycharm gui running tests] trực tiếp từ giao diện đồ hoạ rất đơn giản, nhưng đừng quên kiểm tra kỹ các [tham số (*parameter*) pytest][extra-arguments-pytest] bên dưới để thiết lập đúng ý bạn.
  - Tài liệu chung về chạy kiểm thử và debug trong PyCharm có thể xem [tại đây][pycharm run tests].
  - Các công cụ và hướng dẫn debug bổ sung có thể xem [tại đây][pycharm debugging tools].
    - **Lưu ý**: Plugin `coverage` cho `pytest` sẽ làm hỏng trình debug của PyCharm.
       Xem [cấu hình run/debug: pytest][pycharm debug configuration] để biết thêm thông tin.

<br>

### <a name="spyder-ide">Spyder IDE

[Spyder][spyder-ide] là một IDE Python đa nền tảng, miễn phí và mã nguồn mở, được thiết kế riêng cho cộng đồng khoa học.
Công cụ này thường đi kèm bản phân phối Anaconda Python, nhưng cũng có thể [cài đặt độc lập][spyder standalone installers] và dùng với bất kỳ phiên bản Python nào.
Chúng ta khuyến nghị cài đặt độc lập để đảm bảo tính linh hoạt tối đa và tránh xung đột package.

Spyder hỗ trợ đầy đủ môi trường `venv` và `conda`.
Nó tích hợp sẵn terminal tương tác [IPython][ipython], trình debug tương tác, cùng khả năng vẽ đồ thị và khám phá dữ liệu trực tiếp trong trình soạn thảo.
Việc tích hợp [Jupyter Notebook][spyder notebook plugin] và [công cụ kiểm thử][spyder unittest plugin] được cung cấp thông qua các plugin do cộng đồng phát triển.
Bạn cũng có thể tự viết [plugin của riêng mình][writing spyder plugins] bằng Spyder API.


- <details>
   <summary>Spyder <a href="https://docs.spyder-ide.org/current/installation.html">hướng dẫn cài đặt</a></summary>

  - [Bộ cài đặt độc lập][spyder standalone installers]
  - [Các phương pháp cài đặt thay thế][spyder alternate installation]
  - [Lưu ý khi nâng cấp Spyder][spyder updating install]
  - [Hướng dẫn khắc phục sự cố][spyder troubleshooting guide] của Spyder

  </details>

- <details>
   <summary>Spyder <a href="https://docs.spyder-ide.org/current/quickstart.html">hướng dẫn bắt đầu nhanh</a></summary>

  - [Video những bước đầu tiên][spyder first steps]
  - [Chạy thông qua Anaconda][spyder with Anaconda]
  - [Tạo môi trường conda riêng cho Spyder][spyder conda env]

  </details>

- [FAQ][spyder faq] của Spyder
- Thiết lập [phiên bản Python/môi trường ảo][spyder environments] trong Spyder
- Thiết lập Spyder để chạy kiểm thử `unittest` và `pytest` qua [spyder unittest plugin][spyder unittest plugin]
- Các [plugin Spyder khác][spyder plugins list]

<br>

### <a name="emacs"></a>Emacs

[Emacs][emacs] là trình soạn thảo văn bản miễn phí, mã nguồn mở và tuỳ biến cao, được viết bằng Lisp.
Real Python có một [hướng dẫn cài đặt và thiết lập][emacs setup at real python] rất hay.

- [Emacs Wiki][emacs wiki python programming] cũng có hướng dẫn tốt về lập trình Python với Emacs.
- [Full Stack Python][emacs at fullstack python] cũng tổng hợp nhiều thông tin và liên kết hữu ích để bắt đầu với Emacs.

<br>

### <a name="vim"></a>Vim

[Vim][vimdotorg] là phiên bản miễn phí và "cải tiến" của trình soạn thảo văn bản Unix tiêu chuẩn `vi`.
Công cụ này có mặt trên rất nhiều hệ điều hành và biến thể Linux/Unix khác nhau.
Real Python cung cấp một [hướng dẫn cài đặt và thiết lập][vim setup at real python] rất hữu ích, cùng các bảng tra cứu nhanh tiện lợi tại [vimsheet][vim cheat sheet], [glump][glump vim cheatsheet], và [rtorr][rtorr vim cheat sheet].


Ngay cả khi bạn không chọn viết mã Python bằng `vim`, bạn vẫn nên làm quen với một số lệnh cơ bản.
`vim` hoặc `vi` thường là trình soạn thảo văn bản "cơ bản" hoặc "mặc định" trên các bản phân phối Linux và Unix, và là trình soạn thảo mặc định cho thông điệp commit của `git` (_cùng nhiều tác vụ khác_) trên những hệ thống đó.
Rất có khả năng bạn sẽ gặp một hệ thống *nix cần sửa file cấu hình khi chỉ có sẵn `vi`, nên biết cách [thoát khỏi vim][how do I quit vim] ít nhất cũng là kỹ năng tự vệ hữu ích.

<br>

### <a name="spacemacs"></a>Spacemacs

[Spacemacs][spacemacs] (_[kho mã GitHub][spacemacs github repo]_) là bản phân phối Emacs miễn phí do cộng đồng duy trì, kết hợp tính năng của cả Emacs lẫn Vim.

- Tài liệu chính thức có thể xem [tại đây][spacemacs official docs].
- [Hướng dẫn][opensource spacemacs guide] này trên opensource tóm tắt nhanh các tuỳ chọn cài đặt và cấu hình.
- [Python layer][spacemacs python layer] của Spacemacs bổ sung các tính năng kiểm thử, linting, quản lý môi trường và định dạng mã nguồn.

<br>

### <a name="sublime-text"></a>Sublime Text

[Sublime Text][sublime text 4] là trình soạn thảo mã nguồn có trả phí do *Sublime HQ Pty Ltd* phát triển.
Nó tương tự [VS Code](#visual-studio-code), với rất nhiều [package và plugin][sublime package control] để tuỳ biến.
Bạn cũng có thể [phát triển plugin][sublime plugin development] của riêng mình cho trình soạn thảo này bằng Python.

- [Mua và cài đặt][sublime purchasing and installing] Sublime.
- [Tài liệu chính thức][sublime official docs] và [tài liệu hỗ trợ][sublime support docs] của Sublime.
- [Tài liệu cộng đồng][sublime community docs] của Sublime.
- Full Stack Python có hướng dẫn rất hay về [Sublime Text][sublime at fullstack python], kèm nhiều liên kết đến các bài hướng dẫn.
- Real Python cũng cung cấp hướng dẫn chi tiết về [thiết lập Sublime Text 3][sublime text at real python].
- Dự án Chromium cũng có hướng dẫn [thiết lập và sử dụng][sublime chromium setup].

[Installing Python locally]: https://exercism.org/docs/tracks/Python/installation
[PEP723]: https://packaging.python.org/en/latest/specifications/inline-script-metadata/#inline-script-metadata
[anaconda]: https://www.anaconda.com/products/individual
[astral]: https://astral.sh/about
[bas nihholt]: https://www.nijho.lt/post/python-environments/
[conda command ref]: https://docs.conda.io/projects/conda/en/stable/commands/index.html#conda-vs-pip-vs-virtualenv-commands
[conda-cheatsheet]:  https://docs.conda.io/projects/conda/en/stable/user-guide/cheatsheet.html
[conda-docs]: https://docs.conda.io/projects/conda/en/stable/user-guide/
[conda]: https://docs.conda.io/projects/conda/en/stable/index.html
[condaenv]: https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html
[dev containers]: https://andypickup.com/developing-in-python-with-dev-containers-part-1-setup-f1aeb89cbfed
[docker in vscode]: https://code.visualstudio.com/docs/containers/overview
[docker]: https://www.docker.com/blog/containerized-python-development-part-1/
[emacs at fullstack python]: https://www.fullstackpython.com/emacs.html
[emacs setup at real python]: https://realpython.com/emacs-the-best-python-editor
[emacs wiki python programming]: https://www.emacswiki.org/emacs/PythonProgrammingInEmacs
[emacs]: https://www.gnu.org/software/emacs/
[extra-arguments-pytest]: https://exercism.org/docs/tracks/python/tests#h-extra-arguments
[formatting python in vscode]: https://code.visualstudio.com/docs/python/formatting
[glump vim cheatsheet]: https://www.glump.net/_media/howto/desktop/vim-graphical-cheat-sheet-and-tutorial/vi-vim-cheat-sheet-and-tutorial.pdf
[how do I quit vim]: https://stackoverflow.com/questions/11828270/how-do-i-exit-vim
[ipython]: https://ipython.org/
[jetbrains]: https://www.jetbrains.com/
[linting python in vscode]: https://code.visualstudio.com/docs/python/linting
[miniconda]: https://www.anaconda.com/docs/getting-started/miniconda/system-requirements
[opensource spacemacs guide]: https://opensource.com/article/19/12/spacemacs
[poetry]: https://github.com/python-poetry/poetry
[pycharm config venv]: https://www.jetbrains.com/help/pycharm/creating-virtual-environment.html
[pycharm database tools]: https://www.jetbrains.com/help/pycharm/relational-databases.html
[pycharm debug configuration]: https://www.jetbrains.com/help/pycharm/run-debug-configuration-py-test.html
[pycharm debugging tools]: https://www.jetbrains.com/help/pycharm/debugging-code.html
[pycharm django dev]: https://www.jetbrains.com/help/pycharm/django-support7.html
[pycharm docker]: https://www.jetbrains.com/help/pycharm/docker.html
[pycharm download]: https://www.jetbrains.com/pycharm/download/
[pycharm gui running tests]: https://www.jetbrains.com/help/pycharm/pytest.html#run-pytest-test
[pycharm interpreter config]: https://www.jetbrains.com/help/pycharm/configuring-python-interpreter.html
[pycharm pytest docs]: https://www.jetbrains.com/help/pycharm/pytest.html
[pycharm run tests]: https://www.jetbrains.com/help/pycharm/performing-tests.html
[pyenv on github]: https://github.com/pyenv/pyenv
[pyenv]: https://github.com/pyenv/pyenv
[python extension setup tutorial]: https://code.visualstudio.com/docs/python/python-tutorial
[python testing in vscode]: https://code.visualstudio.com/docs/python/testing
[python web dev in vscode]: https://code.visualstudio.com/docs/python/tutorial-django
[python-debugger]: https://marketplace.visualstudio.com/items?itemName=ms-python.debugpy
[python-environments]: https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-python-envs
[rtorr vim cheat sheet]: https://vim.rtorr.com/
[ruff]: https://docs.astral.sh/ruff/
[rust programming language]: https://rust-lang.org/
[spacemacs github repo]: https://github.com/syl20bnr/spacemacs
[spacemacs official docs]: https://github.com/syl20bnr/spacemacs#documentation
[spacemacs python layer]: https://www.spacemacs.org/layers/+lang/python/README.html
[spacemacs]: https://www.spacemacs.org/
[spyder alternate installation]: https://docs.spyder-ide.org/current/installation.html#alternative-methods
[spyder conda env]: https://docs.spyder-ide.org/current/installation.html#new-conda-environment
[spyder environments]: https://docs.spyder-ide.org/6/faq.html#using-existing-environment
[spyder faq]: https://docs.spyder-ide.org/6/faq.html
[spyder first steps]: https://docs.spyder-ide.org/current/videos/first-steps-with-spyder.html
[spyder notebook plugin]: https://github.com/spyder-ide/spyder-notebook
[spyder plugins list]: https://docs.spyder-ide.org/6/faq.html#using-plugins
[spyder standalone installers]: https://docs.spyder-ide.org/current/installation.html#standalone-installers
[spyder troubleshooting guide]: https://github.com/spyder-ide/spyder/wiki/Troubleshooting-Guide-and-FAQ
[spyder unittest plugin]: https://github.com/spyder-ide/spyder-unittest
[spyder updating install]: https://docs.spyder-ide.org/current/installation.html#updating-spyder
[spyder with Anaconda]: https://docs.spyder-ide.org/current/installation.html#anaconda
[spyder-ide]: https://www.spyder-ide.org/
[sublime at fullstack python]: https://www.fullstackpython.com/sublime-text.html
[sublime chromium setup]: https://chromium.googlesource.com/chromium/src.git/+/HEAD/docs/sublime_ide.md
[sublime community docs]: https://docs.sublimetext.io/
[sublime official docs]: https://www.sublimetext.com/docs/index.html
[sublime package control]: https://packagecontrol.io/
[sublime plugin development]: https://docs.sublimetext.io/guide/extensibility/plugins/
[sublime purchasing and installing]: https://www.sublimetext.com/download
[sublime support docs]: https://www.sublimetext.com/support
[sublime text 4]: https://www.sublimetext.com/
[sublime text at real python]: https://realpython.com/setting-up-sublime-text-3-for-full-stack-python-development/
[ty]: https://docs.astral.sh/ty/
[uv documentation]: https://docs.astral.sh/uv/getting-started/
[uv-working-on-projects]: https://docs.astral.sh/uv/guides/projects/#working-on-projects
[uv]: https://github.com/astral-sh/uv
[venv wrapper tutorial]: https://virtualenvwrapper.readthedocs.io/en/stable/plugins.html#extending-virtualenvwrapper
[venv]: https://docs.python.org/3/tutorial/venv.html
[vim cheat sheet]: https://vimsheet.com/
[vim setup at real python]: https://realpython.com/vim-and-python-a-match-made-in-heaven/
[vimdotorg]: https://glump.net/howto/desktop/vim-graphical-cheat-sheet-and-tutorial/vi-vim-cheat-sheet-and-tutorial.pdf
[virtual environments in vscode]: https://code.visualstudio.com/docs/python/environments
[virtualenvwrapper]: https://virtualenvwrapper.readthedocs.io/en/stable/
[vs code docker plugin]: https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-docker
[vs code jupyter]: https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter
[vs code pylance]: https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance
[vs code python latest release]: https://marketplace.visualstudio.com/items?itemName=ms-python.python
[vs code python settings reference]: https://code.visualstudio.com/docs/python/settings-reference
[vscode]: https://code.visualstudio.com/
[writing spyder plugins]: https://docs.spyder-ide.org/current/workshops/plugin-development.html