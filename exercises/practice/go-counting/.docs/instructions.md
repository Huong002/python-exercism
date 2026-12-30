# Hướng dẫn

Đếm số điểm ghi được trên một bàn cờ vây (Go).

Trong trò chơi cờ vây (còn gọi là baduk, igo, Go và wéiqí), người chơi ghi điểm bằng cách bao vây hoàn toàn các giao điểm trống bằng quân cờ của mình.
Các giao điểm bị bao vây của một người chơi được gọi là lãnh thổ (territory) của họ.

Hãy tính lãnh thổ của mỗi người chơi.
Bạn có thể giả định rằng mọi quân cờ bị mắc kẹt trong lãnh thổ đối phương đều đã được nhấc khỏi bàn cờ.

Hãy xác định lãnh thổ chứa một toạ độ cho trước.

Nhiều giao điểm trống có thể được bao vây cùng một lúc, và khi xét việc bao vây thì chỉ tính các giao điểm lân cận theo chiều ngang và chiều dọc.
Trong sơ đồ dưới đây, các quân cờ có ý nghĩa được đánh dấu "O" và các quân cờ không có ý nghĩa được đánh dấu "I" (bỏ qua).
Khoảng trắng biểu diễn các giao điểm trống.

```text
+----+
|IOOI|
|O  O|
|O OI|
|IOI |
+----+
```

Chính xác hơn, một giao điểm trống thuộc lãnh thổ của một người chơi nếu tất cả các giao điểm lân cận của nó đều là quân cờ của người chơi đó hoặc là giao điểm trống thuộc lãnh thổ của người chơi đó.

Để biết thêm thông tin, xem [Wikipedia][go-wikipedia] hoặc [Sensei's Library][go-sensei].

[go-wikipedia]: https://en.wikipedia.org/wiki/Go_%28game%29
[go-sensei]: https://senseis.xmp.net/
