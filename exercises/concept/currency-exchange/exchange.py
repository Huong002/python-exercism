"""Các hàm tính toán các bước trong việc quy đổi tiền tệ.

Tài liệu về số trong Python: https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex

Tổng quan về quy đổi tiền tệ khi đi du lịch: https://www.compareremit.com/money-transfer-tips/guide-to-exchanging-currency-for-overseas-travel/
"""



def exchange_money(budget, exchange_rate):
    """Tính giá trị ước tính sau khi quy đổi.

    Parameters:
        budget (float): Số tiền bạn dự định quy đổi.
        exchange_rate (float): Giá trị một đơn vị của ngoại tệ.

    Returns:
        float: Giá trị ngoại tệ đã quy đổi mà bạn có thể nhận được.

    Examples:
        >>> exchange_money(127.5, 1.2)
        106.25

        >>> exchange_money(200, 1.10)
        181.82

    Hàm này tính và trả về giá trị (ước tính) của số tiền ngoại tệ đã quy đổi.

    """

    pass


def get_change(budget, exchanging_value):
    """Tính số tiền còn lại sau khi quy đổi.

    Parameters:
        budget (float): Số tiền bạn đang có.
        exchanging_value (float): Số tiền bạn muốn quy đổi ngay lúc này.

    Returns:
        float: Số tiền ban đầu còn lại sau khi quy đổi.

    Examples:
        >>> get_change(127.5, 120.0)
        7.5

        >>> get_change(300.75, 150.25)
        150.50

    Hàm này tính và trả về số tiền còn thừa lại từ ngân sách
    sau khi thực hiện quy đổi.

    """

    pass


def get_value_of_bills(denomination, number_of_bills):
    """Tính tổng giá trị tiền tệ theo mệnh giá hiện tại.

    Parameters:
        denomination (int): Giá trị của một đơn vị tiền (một tờ tiền).
        number_of_bills (int): Tổng số đơn vị tiền (tờ tiền).

    Returns:
        int: Giá trị đã tính của các đơn vị tiền (tờ tiền).

    Examples:
        >>> get_value_of_bills(5, 128)
        640

        >>> get_value_of_bills(15.13, 16)
        242

    Hàm này tính và trả về tổng giá trị của các tờ tiền (không tính phần lẻ thập phân).

    """

    pass


def get_number_of_bills(amount, denomination):
    """Tính số lượng đơn vị tiền (tờ tiền) có trong một số tiền.

    Parameters:
        amount (float): Tổng giá trị ban đầu.
        denomination (int): Giá trị của một đơn vị tiền (một tờ tiền).

    Returns:
        int: Số lượng đơn vị tiền (tờ tiền) có thể nhận được từ số tiền đã cho.

    Examples:
        >>> get_number_of_bills(127.5, 5)
        25

        >>> get_number_of_bills(35.16, 10)
        3

    Hàm này tính và trả về số lượng đơn vị tiền (tờ tiền) có thể
    nhận được từ số tiền đã cho. Chỉ tính tờ nguyên - không tính phần lẻ thập phân.

    """

    pass


def get_leftover_of_bills(amount, denomination):
    """Tính số tiền còn dư sau khi đổi thành các tờ tiền.

    Parameters:
        amount (float): Tổng giá trị ban đầu.
        denomination (int): Giá trị của một đơn vị tiền (một tờ tiền).

    Returns:
        float: Số tiền "còn dư" với mệnh giá hiện tại.

    Examples:
        >>> get_leftover_of_bills(127.5, 20)
        7.5

        >>> get_leftover_of_bills(153.2, 10)
        3.20

    Hàm này tính và trả về số tiền còn dư không thể
    trả lại từ số tiền ban đầu do giới hạn mệnh giá tiền tệ.

    """

    pass


def exchangeable_value(budget, exchange_rate, spread, denomination):
    """Tính giá trị tối đa có thể nhận được bằng loại tiền mới.

    Parameters:
        budget (float): Số tiền bạn dự định quy đổi.
        exchange_rate (float): Giá trị một đơn vị của ngoại tệ.
        spread (int): Phần trăm phí quy đổi được thu.
        denomination (int): Giá trị của một đơn vị tiền (một tờ tiền).

    Returns:
        int: Giá trị tối đa bạn có thể nhận được bằng loại tiền mới.

    Examples:
        >>> exchangeable_value(127.25, 1.20, 10, 20)
        80

        >>> exchangeable_value(127.25, 1.20, 10, 5)
        95

    Note:
        Mệnh giá tiền tệ là một số nguyên và không thể chia nhỏ.

    Hàm này tính và trả về giá trị tối đa của loại tiền mới sau khi
    xác định tỉ giá cộng với phần chênh lệch (spread).
    """

    pass
