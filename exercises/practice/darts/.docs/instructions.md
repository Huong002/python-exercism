# Hướng dẫn

Tính số điểm ghi được trong một lần ném của trò chơi Darts (ném phi tiêu).

[Darts][darts] là một trò chơi mà người chơi ném phi tiêu vào một [bia mục tiêu][darts-target].

Trong phiên bản trò chơi cụ thể của chúng ta, bia mục tiêu thưởng 4 mức điểm khác nhau, tùy thuộc vào vị trí phi tiêu rơi xuống:

![Bảng điểm phi tiêu của chúng ta với các giá trị từ ném trượt hoàn toàn đến trúng tâm](https://assets.exercism.org/images/exercises/darts/darts-scoreboard.svg)

- Nếu phi tiêu rơi ra ngoài bia mục tiêu, người chơi không ghi được điểm nào (0 điểm).
- Nếu phi tiêu rơi vào vòng tròn ngoài của bia mục tiêu, người chơi ghi được 1 điểm.
- Nếu phi tiêu rơi vào vòng tròn giữa của bia mục tiêu, người chơi ghi được 5 điểm.
- Nếu phi tiêu rơi vào vòng tròn trong của bia mục tiêu, người chơi ghi được 10 điểm.

Vòng tròn ngoài có bán kính 10 đơn vị (tương đương với tổng bán kính của toàn bộ bia mục tiêu), vòng tròn giữa có bán kính 5 đơn vị, và vòng tròn trong có bán kính 1 đơn vị.
Tất nhiên, tất cả đều có cùng tâm — tức là các hình tròn này [đồng tâm][concentric], được xác định bởi toạ độ (0, 0).

Cho một điểm trên bia mục tiêu (được xác định bởi [toạ độ Descartes][cartesian-coordinates] `x` và `y`, trong đó `x` và `y` là [số thực][real-numbers]), hãy tính số điểm chính xác mà một mũi phi tiêu rơi tại điểm đó ghi được.

## Ghi công

Hình ảnh bảng điểm được tạo bởi [habere-et-dispertire][habere-et-dispertire] bằng [Inkscape][inkscape].

[darts]: https://en.wikipedia.org/wiki/Darts
[darts-target]: https://en.wikipedia.org/wiki/Darts#/media/File:Darts_in_a_dartboard.jpg
[concentric]: https://mathworld.wolfram.com/ConcentricCircles.html
[cartesian-coordinates]: https://www.mathsisfun.com/data/cartesian-coordinates.html
[real-numbers]: https://www.mathsisfun.com/numbers/real-numbers.html
[habere-et-dispertire]: https://exercism.org/profiles/habere-et-dispertire
[inkscape]: https://en.wikipedia.org/wiki/Inkscape
