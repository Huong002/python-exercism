# Hướng dẫn

Đối với một trò chơi [Dungeons & Dragons][dnd], mỗi người chơi bắt đầu bằng cách tạo một nhân vật để chơi cùng.
Nhân vật này, trong số những thứ khác, có sáu chỉ số năng lực: sức mạnh (strength), sự khéo léo (dexterity), thể chất (constitution), trí tuệ (intelligence), sự thông thái (wisdom) và sức lôi cuốn (charisma).
Sáu chỉ số này có điểm số được xác định ngẫu nhiên.
Bạn làm điều này bằng cách gieo bốn viên xúc xắc 6 mặt và ghi lại tổng của ba viên lớn nhất.
Bạn làm điều này sáu lần, mỗi lần cho một chỉ số.

Điểm máu (hitpoints) ban đầu của nhân vật là 10 + hệ số điều chỉnh thể chất (constitution modifier) của nhân vật.
Để tìm hệ số điều chỉnh thể chất của nhân vật, lấy thể chất của nhân vật trừ đi 10, chia cho 2 và làm tròn xuống.

Hãy viết một trình tạo nhân vật ngẫu nhiên tuân theo các quy tắc trên.

Ví dụ, sáu lần gieo bốn viên xúc xắc có thể trông như sau:

- 5, 3, 1, 6: Bạn bỏ số 1 và cộng 5 + 3 + 6 = 14, gán cho sức mạnh (strength).
- 3, 2, 5, 3: Bạn bỏ số 2 và cộng 3 + 5 + 3 = 11, gán cho sự khéo léo (dexterity).
- 1, 1, 1, 1: Bạn bỏ số 1 và cộng 1 + 1 + 1 = 3, gán cho thể chất (constitution).
- 2, 1, 6, 6: Bạn bỏ số 1 và cộng 2 + 6 + 6 = 14, gán cho trí tuệ (intelligence).
- 3, 5, 3, 4: Bạn bỏ số 3 và cộng 5 + 3 + 4 = 12, gán cho sự thông thái (wisdom).
- 6, 6, 6, 6: Bạn bỏ số 6 và cộng 6 + 6 + 6 = 18, gán cho sức lôi cuốn (charisma).

Vì thể chất là 3, hệ số điều chỉnh thể chất là -4 và điểm máu là 6.

~~~~exercism/note
Hầu hết các ngôn ngữ lập trình đều có bộ tạo số (giả) ngẫu nhiên, nhưng rất ít ngôn ngữ lập trình được thiết kế để gieo xúc xắc.
Một ngôn ngữ như vậy là [Troll][troll].

[troll]: https://di.ku.dk/Ansatte/?pure=da%2Fpublications%2Ftroll-a-language-for-specifying-dicerolls(84a45ff0-068b-11df-825d-000ea68e967b)%2Fexport.html
~~~~

[dnd]: https://en.wikipedia.org/wiki/Dungeons_%26_Dragons
