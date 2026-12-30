"""Các hàm để theo dõi bài poker và các tác vụ liên quan đến bài tây.

Tài liệu về list trong Python: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
    """Tạo một list chứa số vòng hiện tại và hai vòng tiếp theo.

    Parameters:
        number (int): Số vòng hiện tại.

    Returns:
        list: Số vòng hiện tại và hai vòng kế tiếp.
    """

    return [number, number + 1, number + 2]


def concatenate_rounds(rounds_1, rounds_2):
    """Nối hai list chứa các số vòng chơi.

    Parameters:
        rounds_1 (list): Các vòng đầu tiên đã chơi.
        rounds_2 (list): Nhóm vòng thứ hai đã chơi.

    Returns:
        list: Toàn bộ các vòng đã chơi.
    """

    return rounds_1 + rounds_2


def list_contains_round(rounds, number):
    """Kiểm tra xem list các vòng chơi có chứa số vòng chỉ định hay không.

    Parameters:
        rounds (list): Các vòng đã chơi.
        number (int): Số vòng.

    Returns:
        bool: Vòng đó đã được chơi hay chưa?
    """

    return number in rounds


def card_average(hand):
    """Tính và trả về giá trị trung bình của các lá bài trong list.

    Parameters:
        hand (list): Các lá bài trên tay.

    Returns:
        float: Giá trị trung bình của các lá bài trên tay.
    """

    return sum(hand) / len(hand)


def approx_average_is_average(hand):
    """Trả về việc (trung bình của lá đầu và lá cuối) HOẶC (lá 'ở giữa') == giá trị trung bình đã tính hay không.

    Parameters:
        hand (list): Các lá bài trên tay.

    Returns:
        bool: Có giá trị trung bình xấp xỉ nào bằng `true average` không?
    """

    real_average = card_average(hand)

    if card_average([hand[0], hand[-1]]) == real_average:
        is_same = True
    elif hand[len(hand) // 2] == real_average:
        is_same = True
    else:
        is_same = False

    return is_same


def average_even_is_average_odd(hand):
    """Trả về việc (trung bình các lá bài ở chỉ số chẵn) == (trung bình các lá bài ở chỉ số lẻ) hay không.

    Parameters:
        hand (list): Các lá bài trên tay.

    Returns:
        bool: Trung bình các chỉ số chẵn và lẻ có bằng nhau không?
    """

    return card_average(hand[::2]) == card_average(hand[1::2])


def maybe_double_last(hand):
    """Nhân đôi giá trị lá Jack ở vị trí chỉ số cuối cùng.

    Parameters:
        hand (list): Các lá bài trên tay.

    Returns:
        list: Bài trên tay với giá trị lá Jack (nếu có) được nhân đôi.
    """

    if hand[-1] == 11:
        hand[-1] *= 2

    return hand
