"""Các hàm hỗ trợ chơi và tính điểm trò chơi Blackjack.

Cách chơi Blackjack:    https://bicyclecards.com/how-to-play/blackjack/
Bộ bài "tiêu chuẩn":    https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card):
    """Xác định giá trị điểm của một lá bài.

    Parameters:
        card (str): Lá bài đã cho.

    Returns:
        int: Giá trị của lá bài đã cho. Xem các giá trị bên dưới.

        1.  'J', 'Q', hoặc 'K' (còn gọi là "lá bài hình") = 10
        2.  'A' (lá át) = 1
        3.  '2' - '10' = giá trị số tương ứng.
    """

    pass


def higher_card(card_one, card_two):
    """Xác định lá bài nào có giá trị cao hơn trên tay.

    Parameters:
        card_one (str): Lá bài đầu tiên được chia trên tay. Xem các giá trị bên dưới.
        card_two (str): Lá bài thứ hai được chia trên tay. Xem các giá trị bên dưới.

        1.  'J', 'Q', hoặc 'K' (còn gọi là "lá bài hình") = 10
        2.  'A' (lá át) = 1
        3.  '2' - '10' = giá trị số tương ứng.

    Returns:
        str or tuple: Tuple kết quả chứa cả hai lá bài nếu chúng có giá trị bằng nhau.
    """

    pass


def value_of_ace(card_one, card_two):
    """Tính giá trị có lợi nhất cho lá át sắp tới.

    Parameters:
        card_one (str): Lá bài đầu tiên được chia trên tay. Xem các giá trị bên dưới.
        card_two (str): Lá bài thứ hai được chia trên tay. Xem các giá trị bên dưới.

        1.  'J', 'Q', hoặc 'K' (còn gọi là "lá bài hình") = 10
        2.  'A' (lá át) = 11 (nếu đã có sẵn trên tay)
        3.  '2' - '10' = giá trị số tương ứng.

    Returns:
        int: Hoặc 1 hoặc 11, là giá trị của lá át sắp tới.
    """

    pass


def is_blackjack(card_one, card_two):
    """Xác định xem bài trên tay có phải là 'natural' hay 'blackjack' không.

    Parameters:
        card_one (str): Lá bài đầu tiên được chia trên tay. Xem các giá trị bên dưới.
        card_two (str): Lá bài thứ hai được chia trên tay. Xem các giá trị bên dưới.

        1.  'J', 'Q', hoặc 'K' (còn gọi là "lá bài hình") = 10
        2.  'A' (lá át) = 11 (nếu đã có sẵn trên tay)
        3.  '2' - '10' = giá trị số tương ứng.

    Returns:
        bool: Bài trên tay có phải là blackjack (hai lá có tổng 21) hay không.
    """

    pass


def can_split_pairs(card_one, card_two):
    """Xác định xem người chơi có thể tách bài trên tay thành hai tụ hay không.

    Parameters:
        card_one (str): Lá bài thứ nhất trên tay.
        card_two (str): Lá bài thứ hai trên tay.

   Returns:
        bool: Có thể tách bài thành hai tụ không? (tức là hai lá có cùng giá trị).
    """

    pass


def can_double_down(card_one, card_two):
    """Xác định xem người chơi Blackjack có thể cược gấp đôi (double down) hay không.

    Parameters:
        card_one (str): Lá bài thứ nhất trên tay.
        card_two (str): Lá bài thứ hai trên tay.

    Returns:
        bool: Có thể cược gấp đôi bài trên tay không? (tức là tổng điểm bằng 9, 10 hoặc 11).
    """

    pass
