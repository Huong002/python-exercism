"""Các hàm theo dõi các ván bài poker và các tác vụ bài đa dạng.

Tài liệu về list trong Python: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
    """Tạo một list chứa số vòng hiện tại và hai vòng tiếp theo.

    Parameters:
        number (int): Số vòng hiện tại.

    Returns:
        list: Số vòng hiện tại và hai số tiếp theo.
    """

    pass


def concatenate_rounds(rounds_1, rounds_2):
    """Nối hai list chứa số vòng chơi.

    Parameters:
        rounds_1 (list): Nhóm các vòng chơi đầu tiên.
        rounds_2 (list): Nhóm các vòng chơi thứ hai.

    Returns:
        list: Tất cả các vòng đã chơi.
    """

    pass


def list_contains_round(rounds, number):
    """Kiểm tra xem list các vòng chơi có chứa số vòng chỉ định không.

    Parameters:
        rounds (list): Các vòng đã chơi.
        number (int): Số vòng chơi.

    Returns:
        bool: Vòng đó đã được chơi chưa?
    """

    pass


def card_average(hand):
    """Tính và trả về giá trị lá bài trung bình từ list.

    Parameters:
        hand (list): Các lá bài trên tay.

    Returns:
        float: Giá trị trung bình của các lá bài trên tay.
    """

    pass


def approx_average_is_average(hand):
    """Trả về liệu (trung bình của lá đầu và lá cuối) HOẶC (lá 'ở giữa') == giá trị trung bình đã tính.

    Parameters:
        hand (list): Các lá bài trên tay.

    Returns:
        bool: Một trong các giá trị trung bình xấp xỉ có bằng `true average` hay không?
    """

    pass


def average_even_is_average_odd(hand):
    """Trả về liệu (trung bình của các lá ở chỉ số chẵn) == (trung bình của các lá ở chỉ số lẻ).

    Parameters:
        hand (list): Các lá bài trên tay.

    Returns:
        bool: Giá trị trung bình ở chỉ số chẵn và lẻ có bằng nhau không?
    """

    pass


def maybe_double_last(hand):
    """Nhân đôi giá trị của lá Jack ở vị trí chỉ số cuối cùng.

    Parameters:
        hand (list): Các lá bài trên tay.

    Returns:
        list: Bộ bài trên tay với giá trị lá Jack (nếu có) được nhân đôi.
    """

    pass
