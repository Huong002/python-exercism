<a id="instructions"></a>
# Hướng dẫn

Nhận vào một mảng lồng nhau có độ sâu bất kỳ và trả về một mảng đã được làm phẳng hoàn toàn.

Lưu ý rằng một số track ngôn ngữ có thể chứa các giá trị kiểu null trong mảng đầu vào, và cách biểu diễn các giá trị này khác nhau tuỳ từng track.
Những giá trị như vậy cần được loại bỏ khỏi mảng đã làm phẳng.

Ngoài ra, đầu vào có thể thuộc một kiểu dữ liệu (*data type*) khác và chứa các kiểu khác nhau, tuỳ thuộc vào từng track.

Hãy kiểm tra bộ test để biết chi tiết.

<a id="example"></a>
## Ví dụ

đầu vào: `[1, [2, 6, null], [[null, [4]], 5]]`

đầu ra: `[1, 2, 6, 4, 5]`
