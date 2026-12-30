# Hướng dẫn

Nhiệm vụ của bạn là tạo một chương trình cài đặt thuật toán Sàng Eratosthenes (*Sieve of Eratosthenes*) để tìm tất cả các số nguyên tố nhỏ hơn hoặc bằng một số cho trước.

Số nguyên tố là số lớn hơn 1 và chỉ chia hết cho 1 và chính nó.
Ví dụ: 2, 3, 5, 7, 11 và 13 là các số nguyên tố.
Ngược lại, 6 _không_ phải là số nguyên tố vì ngoài 1 và chính nó, nó còn chia hết cho 2 và 3.

Để sử dụng Sàng Eratosthenes, trước tiên hãy viết ra tất cả các số từ 2 cho đến và bao gồm số đã cho.
Sau đó, thực hiện các bước sau:

1. Tìm số chưa được đánh dấu tiếp theo (bỏ qua các số đã đánh dấu).
   Đây là một số nguyên tố.
2. Đánh dấu tất cả các bội số của số nguyên tố đó là **không phải** số nguyên tố.

Lặp lại các bước trên cho đến khi bạn đã đi qua mọi số.
Cuối cùng, tất cả các số chưa được đánh dấu đều là số nguyên tố.

~~~~exercism/note
Sàng Eratosthenes đánh dấu các bội số của mỗi số nguyên tố bằng phép cộng (cộng lặp lại số nguyên tố đó) hoặc phép nhân (tính trực tiếp các bội số của nó), thay vì kiểm tra từng số xem có chia hết hay không.

Các bài kiểm thử không kiểm tra xem bạn đã cài đặt đúng thuật toán hay chưa, mà chỉ kiểm tra xem bạn có trả về đúng các số nguyên tố hay không.
~~~~

## Ví dụ

Giả sử bạn đang tìm các số nguyên tố nhỏ hơn hoặc bằng 10.

- Viết ra 2, 3, 4, 5, 6, 7, 8, 9, 10, để tất cả ở trạng thái chưa đánh dấu.

  ```text
  2 3 4 5 6 7 8 9 10
  ```

- 2 chưa được đánh dấu và do đó là số nguyên tố.
  Đánh dấu 4, 6, 8 và 10 là "không phải số nguyên tố".

  ```text
  2 3 [4] 5 [6] 7 [8] 9 [10]
  ↑
  ```

- 3 chưa được đánh dấu và do đó là số nguyên tố.
  Đánh dấu 6 và 9 là không phải số nguyên tố _(đánh dấu 6 là tuỳ chọn - vì nó đã được đánh dấu trước đó)_.

  ```text
  2 3 [4] 5 [6] 7 [8] [9] [10]
    ↑
  ```

- 4 đã được đánh dấu là "không phải số nguyên tố", nên chúng ta bỏ qua nó.

  ```text
  2 3 [4] 5 [6] 7 [8] [9] [10]
       ↑
  ```

- 5 chưa được đánh dấu và do đó là số nguyên tố.
  Đánh dấu 10 là không phải số nguyên tố _(tuỳ chọn - vì nó đã được đánh dấu trước đó)_.

  ```text
  2 3 [4] 5 [6] 7 [8] [9] [10]
          ↑
  ```

- 6 đã được đánh dấu là "không phải số nguyên tố", nên chúng ta bỏ qua nó.

  ```text
  2 3 [4] 5 [6] 7 [8] [9] [10]
             ↑
  ```

- 7 chưa được đánh dấu và do đó là số nguyên tố.

  ```text
  2 3 [4] 5 [6] 7 [8] [9] [10]
                ↑
  ```

- 8 đã được đánh dấu là "không phải số nguyên tố", nên chúng ta bỏ qua nó.

  ```text
  2 3 [4] 5 [6] 7 [8] [9] [10]
                   ↑
  ```

- 9 đã được đánh dấu là "không phải số nguyên tố", nên chúng ta bỏ qua nó.

  ```text
  2 3 [4] 5 [6] 7 [8] [9] [10]
                       ↑
  ```

- 10 đã được đánh dấu là "không phải số nguyên tố", nên chúng ta dừng lại vì không còn số nào để kiểm tra nữa.

  ```text
  2 3 [4] 5 [6] 7 [8] [9] [10]
                           ↑
  ```

Bạn đã kiểm tra tất cả các số và thấy rằng 2, 3, 5 và 7 vẫn chưa được đánh dấu, nghĩa là chúng là các số nguyên tố nhỏ hơn hoặc bằng 10.
