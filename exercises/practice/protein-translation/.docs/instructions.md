<a id="instructions"></a>
# Hướng dẫn

Nhiệm vụ của bạn là dịch các trình tự RNA thành protein.

Các mạch RNA được cấu tạo từ những bộ ba nucleotide gọi là **codon**.
Mỗi codon dịch thành một **axit amin**.
Khi nối lại với nhau, các axit amin đó tạo thành một protein.

Trong thực tế, có 64 codon tương ứng với 20 axit amin.
Tuy nhiên, trong bài tập này bạn chỉ cần dùng một vài codon trong số 64 codon có thể có.
Chúng được liệt kê bên dưới:

| Codon              | Axit amin     |
| ------------------ | ------------- |
| AUG                | Methionine    |
| UUU, UUC           | Phenylalanine |
| UUA, UUG           | Leucine       |
| UCU, UCC, UCA, UCG | Serine        |
| UAU, UAC           | Tyrosine      |
| UGU, UGC           | Cysteine      |
| UGG                | Tryptophan    |
| UAA, UAG, UGA      | STOP          |

Ví dụ, chuỗi RNA “AUGUUUUCU” có ba codon: “AUG”, “UUU” và “UCU”.
Chúng lần lượt ánh xạ tới Methionine, Phenylalanine, và Serine.

<a id="stop-codons"></a>
## Các codon “STOP”

Bạn sẽ thấy trong bảng trên có ba **codon “STOP”**.
Nếu gặp bất kỳ codon nào trong số này, hãy bỏ qua phần còn lại của trình tự — protein đã hoàn thành.

Ví dụ, “AUGUUUUCUUAAAUG” chứa một codon STOP (“UAA”).
Ngay khi tới điểm đó, chúng ta dừng xử lý.
Do đó chúng ta chỉ xét phần đứng trước nó (tức là “AUGUUUUCU”), không xét các codon tiếp theo sau nó (tức là “AUG”).

Tìm hiểu thêm về [dịch mã protein trên Wikipedia][protein-translation].

[protein-translation]: https://en.wikipedia.org/wiki/Translation_(biology)
