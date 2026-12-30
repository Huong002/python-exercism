"""Các hàm tự động hoá hệ thống bán vé của hãng hàng không Conda."""

import math

SEATS_IN_ROW = ['A', 'B', 'C', 'D']


def generate_seat_letters(number):
    """Sinh một chuỗi các chữ cái cho ghế máy bay.

    Parameters:
        number (int): Tổng số chữ cái ghế cần sinh.

    Returns:
        generator: Một generator trả về các chữ cái ghế.

    Note:
        Các chữ cái ghế được sinh từ A đến D.
        Sau D, chuỗi lại bắt đầu từ A.
        Ví dụ: A, B, C, D, A, B

    """

    for seat in range(number):
        yield SEATS_IN_ROW[seat % 4]


def generate_seats(number):
    """Sinh một chuỗi các mã định danh cho ghế máy bay.

    Parameters:
        number (int): Tổng số ghế cần sinh.

    Returns:
        generator: Một generator trả về các số ghế.

    Note:
        Một số ghế gồm số hàng và chữ cái ghế.
        Không có hàng 13, và mỗi hàng có 4 ghế.

        Các ghế cần được sắp xếp từ thấp đến cao.
        Ví dụ: 3C, 3D, 4A, 4B

    """

    number = number + 4 if number >= 13 else number
    letters = generate_seat_letters(number)
    for seat in range(number):
        row_number = math.ceil((seat+1) / 4)
        if row_number != 13:
            yield f'{str(row_number)}{next(letters)}'

    # return (f'{str(row_number)}{next(letters)}' for seat in range(number)
    #         if (row_number := math.ceil((seat+1) / 4)) and row_number != 13)


def assign_seats(passengers):
    """Phân bổ ghế cho hành khách.

    Parameters:
        passengers (list[str]): Một list các chuỗi chứa tên hành khách.

    Returns:
        dict: Với tên hành khách làm khoá và số ghế làm giá trị.
        Ví dụ đầu ra: {"Adele": "1A", "Björk": "1B"}

    """

    number = len(passengers)
    output = {}
    for passenger, seat_number in zip(passengers, generate_seats(number)):
        output[passenger] = seat_number
    return output


def generate_codes(seat_numbers, flight_id):
    """Sinh mã cho vé máy bay.

    Parameters:
        seat_numbers (list[str]): Một list các số ghế.
        flight_id (str): Một chuỗi chứa mã định danh chuyến bay.

    Returns:
        generator: Một generator trả về các mã vé dài 12 ký tự.

    """

    for seat in seat_numbers:
        base_string = f'{seat}{flight_id}'
        yield base_string + '0' * (12 - len(base_string))
