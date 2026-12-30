# Hướng dẫn

Mỗi chúng ta đều thừa hưởng từ cha mẹ sinh học một tập hợp các chỉ dẫn hóa học gọi là DNA, thứ ảnh hưởng đến cách cơ thể chúng ta được cấu tạo.
Mọi sự sống được biết đến đều phụ thuộc vào DNA!

> Lưu ý: Bạn không cần phải hiểu gì về nucleotide hay DNA để hoàn thành bài tập này.

DNA là một chuỗi (*string*) dài gồm các chất hóa học khác và quan trọng nhất là bốn nucleotide: adenine, cytosine, guanine và thymine.
Một chuỗi DNA duy nhất có thể chứa hàng tỷ nucleotide trong số bốn loại này và thứ tự xuất hiện của chúng rất quan trọng!
Chúng ta gọi thứ tự các nucleotide này trong một đoạn DNA là một "trình tự DNA".

Chúng ta biểu diễn một trình tự DNA như một tập hợp có thứ tự gồm bốn nucleotide này, và cách phổ biến để làm điều đó là dùng một chuỗi các ký tự chẳng hạn như "ATTACG" cho một trình tự DNA gồm 6 nucleotide.
'A' đại diện cho adenine, 'C' đại diện cho cytosine, 'G' đại diện cho guanine và 'T' đại diện cho thymine.

Cho một chuỗi biểu diễn một trình tự DNA, hãy đếm số lượng từng loại nucleotide có mặt.
Nếu chuỗi chứa các ký tự không phải A, C, G hoặc T thì nó không hợp lệ và bạn cần báo lỗi.

Ví dụ:

```text
"GATTACA" -> 'A': 3, 'C': 1, 'G': 1, 'T': 2
"INVALID" -> error
```
