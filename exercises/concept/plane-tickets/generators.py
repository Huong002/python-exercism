"""Các hàm tự động hoá hệ thống bán vé của hãng hàng không Conda."""


def generate_seat_letters(number):
    """Tạo một chuỗi chữ cái cho ghế ngồi trên máy bay.

    Parameters:
        number (int): Tổng số chữ cái ghế cần tạo.

    Returns:
        generator: Một generator trả về từng chữ cái ghế ngồi.

    Note:
        Chữ cái ghế được tạo từ A đến D.
        Sau D, dãy lặp lại bắt đầu từ A.
        Ví dụ: A, B, C, D, A, B

    """

    pass


def generate_seats(number):
    """Tạo một chuỗi mã định danh cho ghế ngồi trên máy bay.

    Parameters:
        number (int): Tổng số ghế cần tạo.

    Returns:
        generator: Một generator trả về từng số ghế.

    Note:
        Mỗi số ghế gồm số hàng và chữ cái ghế.
        Không có hàng 13, và mỗi hàng có 4 ghế.

        Các ghế nên được sắp xếp từ thấp đến cao.
        Ví dụ: 3C, 3D, 4A, 4B

    """

    pass


def assign_seats(passengers):
    """Phân ghế cho hành khách.

    Parameters:
        passengers (list[str]): Một list các chuỗi chứa tên hành khách.

    Returns:
        dict: Với tên hành khách làm khoá và số ghế làm giá trị.
        Ví dụ đầu ra: {"Adele": "1A", "Björk": "1B"}

    """

    pass


def generate_codes(seat_numbers, flight_id):
    """Tạo mã cho vé máy bay.

    Parameters:
        seat_numbers (list[str]): Một list các số ghế.
        flight_id (str): Một chuỗi chứa mã chuyến bay.

    Returns:
        generator: Một generator trả về các mã vé dài 12 ký tự.

    """

    pass
