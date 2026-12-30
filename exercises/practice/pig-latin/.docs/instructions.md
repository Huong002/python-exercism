# Hướng dẫn

Nhiệm vụ của bạn là dịch văn bản từ tiếng Anh sang Pig Latin.
Quy tắc dịch được định nghĩa bằng bốn quy tắc dựa trên mẫu nguyên âm và phụ âm ở đầu một từ.
Các quy tắc này xét đến cách mỗi từ sử dụng nguyên âm và phụ âm:

- nguyên âm: các chữ cái `a`, `e`, `i`, `o`, và `u`
- phụ âm: 21 chữ cái còn lại trong bảng chữ cái tiếng Anh

## Quy tắc 1

Nếu một từ bắt đầu bằng một nguyên âm, hoặc bắt đầu bằng `"xr"` hoặc `"yt"`, hãy thêm âm `"ay"` vào cuối từ.

Ví dụ:

- `"apple"` -> `"appleay"` (bắt đầu bằng nguyên âm)
- `"xray"` -> `"xrayay"` (bắt đầu bằng `"xr"`)
- `"yttria"` -> `"yttriaay"` (bắt đầu bằng `"yt"`)

## Quy tắc 2

Nếu một từ bắt đầu bằng một hoặc nhiều phụ âm, trước tiên hãy chuyển các phụ âm đó ra cuối từ rồi thêm âm `"ay"` vào cuối từ.

Ví dụ:

- `"pig"` -> `"igp"` -> `"igpay"` (bắt đầu bằng một phụ âm)
- `"chair"` -> `"airch"` -> `"airchay"` (bắt đầu bằng nhiều phụ âm)
- `"thrush"` -> `"ushthr"` -> `"ushthray"` (bắt đầu bằng nhiều phụ âm)

## Quy tắc 3

Nếu một từ bắt đầu bằng không hoặc nhiều phụ âm theo sau bởi `"qu"`, trước tiên hãy chuyển các phụ âm đó (nếu có) cùng phần `"qu"` ra cuối từ, rồi thêm âm `"ay"` vào cuối từ.

Ví dụ:

- `"quick"` -> `"ickqu"` -> `"ickquay"` (bắt đầu bằng `"qu"`, không có phụ âm đứng trước)
- `"square"` -> `"aresqu"` -> `"aresquay"` (bắt đầu bằng một phụ âm theo sau bởi `"qu"`)

## Quy tắc 4

Nếu một từ bắt đầu bằng một hoặc nhiều phụ âm theo sau bởi `"y"`, trước tiên hãy chuyển các phụ âm đứng trước `"y"` ra cuối từ, rồi thêm âm `"ay"` vào cuối từ.

Một vài ví dụ:

- `"my"` -> `"ym"` -> `"ymay"` (bắt đầu bằng một phụ âm theo sau bởi `"y"`)
- `"rhythm"` -> `"ythmrh"` -> `"ythmrhay"` (bắt đầu bằng nhiều phụ âm theo sau bởi `"y"`)
