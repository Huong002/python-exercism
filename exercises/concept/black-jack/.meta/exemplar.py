"""Các hàm hỗ trợ chơi và tính điểm trò chơi blackjack.

Cách chơi blackjack:    https://bicyclecards.com/how-to-play/blackjack/
Bộ bài tây "tiêu chuẩn": https://en.wikipedia.org/wiki/Standard_52-card_deck
"""


def value_of_card(card):
    """Xác định giá trị tính điểm của một lá bài.

    Parameters:
        card (str): Lá bài đã cho.

    Returns:
        int: Giá trị của lá bài đã cho. Xem bên dưới để biết quy tắc tính giá trị.

        1.  'J', 'Q', hoặc 'K' (còn gọi là "lá hình") = 10
        2.  'A' (lá át) = 1
        3.  '2' - '10' = giá trị số tương ứng.
    """

    if card in ('JQK'):
        value = 10

    elif card == 'A':
        value = 1

    else:
        value = int(card)

    return value


def higher_card(card_one, card_two):
    """Xác định lá bài nào có giá trị cao hơn trên tay.

    Parameters:
        card_one (str): Lá bài thứ nhất được chia trên tay. Xem bên dưới để biết giá trị.
        card_two (str): Lá bài thứ hai được chia trên tay. Xem bên dưới để biết giá trị.

        1.  'J', 'Q', hoặc 'K' (còn gọi là "lá hình") = 10
        2.  'A' (lá át) = 1
        3.  '2' - '10' = giá trị số tương ứng.

    Returns:
        str or tuple: Tuple kết quả chứa cả hai lá bài nếu chúng có giá trị bằng nhau.
    """

    card_one_value = value_of_card(card_one)
    card_two_value = value_of_card(card_two)

    if card_one_value == card_two_value:
        result = card_one, card_two

    elif card_one_value > card_two_value:
        result = card_one

    else:
        result = card_two

    return result


def value_of_ace(card_one, card_two):
    """Tính giá trị có lợi nhất cho lá át sắp tới.

    Parameters:
        card_one (str): Lá bài thứ nhất được chia trên tay. Xem bên dưới để biết giá trị.
        card_two (str): Lá bài thứ hai được chia trên tay. Xem bên dưới để biết giá trị.

        1.  'J', 'Q', hoặc 'K' (còn gọi là "lá hình") = 10
        2.  'A' (lá át) = 11 (nếu đã có sẵn trên tay)
        3.  '2' - '10' = giá trị số tương ứng.

    Returns:
        int: Giá trị 1 hoặc 11, tương ứng với giá trị của lá át sắp tới.
    """

    card_one_value = 11 if card_one == 'A' else value_of_card(card_one)
    card_two_value = 11 if card_two == 'A' else value_of_card(card_two)

    ace_value = 1 if 11 + (card_one_value + card_two_value) > 21 else 11

    return ace_value


def is_blackjack(card_one, card_two):
    """Xác định xem bài trên tay có phải là 'natural' hay 'blackjack' hay không.

    Parameters:
        card_one (str): Lá bài thứ nhất được chia trên tay. Xem bên dưới để biết giá trị.
        card_two (str): Lá bài thứ hai được chia trên tay. Xem bên dưới để biết giá trị.

        1.  'J', 'Q', hoặc 'K' (còn gọi là "lá hình") = 10
        2.  'A' (lá át) = 11 (nếu đã có sẵn trên tay)
        3.  '2' - '10' = giá trị số tương ứng.

    Returns:
        bool: Bài trên tay có phải là blackjack không (hai lá bài có tổng bằng 21).
    """

    return (card_one == 'A' or card_two == 'A') and (value_of_card(card_one) == 10 or value_of_card(card_two) == 10)


def can_split_pairs(card_one, card_two):
    """Xác định xem người chơi có thể tách bài thành hai tay hay không.

    Parameters:
        card_one (str): Lá bài thứ nhất trên tay.
        card_two (str): Lá bài thứ hai trên tay.

   Returns:
        bool: Có thể tách bài thành hai đôi không? (tức là hai lá bài có cùng giá trị).
    """

    return value_of_card(card_one) == value_of_card(card_two)


def can_double_down(card_one, card_two):
    """Xác định xem người chơi blackjack có thể đặt cược gấp đôi (double down) hay không.

    Parameters:
        card_one (str): Lá bài thứ nhất trên tay.
        card_two (str): Lá bài thứ hai trên tay.

    Returns:
        bool: Có thể đặt cược gấp đôi cho bài trên tay không? (tức là tổng điểm là 9, 10 hoặc 11).
    """

    return 8 < value_of_card(card_one) + value_of_card(card_two) < 12
