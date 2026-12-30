def new_seating_chart(size=22):
    """Tạo một sơ đồ chỗ ngồi mới.

    :param size: int - số lượng chỗ ngồi trong sơ đồ.
    :return: dict - chứa số lượng chỗ ngồi được chỉ định và các giá trị giữ chỗ.
    """

    return {number: None for number in range(1, size + 1)}


def arrange_reservations(guests=None):
    """Xếp khách vào các chỗ ngồi.

    :param guest_list: list - danh sách tên khách đặt chỗ trước.
    :return: dict - dict có kích thước mặc định với khách đã được xếp chỗ,
             và các giá trị giữ chỗ cho ghế trống.
    """

    seats = new_seating_chart()

    if guests:
        for seat_number in range(1, len(guests)):
            seats[seat_number] = guests[seat_number]
    return seats


def find_all_available_seats(seats):
    """Tìm và trả về số thứ tự của các chỗ ngồi chưa được xếp khách.

    :param seats: dict - sơ đồ chỗ ngồi.
    :return: list - danh sách số thứ tự chỗ ngồi còn trống để đặt trước.
    """

    available = []
    for seat_num, value in seats.items():
        if value is None:
            available.append(seat_num)
    return available


def current_empty_seat_capacity(seats):
    """Tìm số lượng chỗ ngồi hiện đang trống.

    :param seats: dict - dict chứa các chỗ ngồi đã đặt.
    :return: int - số lượng chỗ ngồi trống.
    """

    count = 0
    for value in seats.values():
        if value is None:
            count += 1
    return count


def accommodate_waiting_guests(seats, guests):
    """Đánh giá xem có thể sắp xếp chỗ ngồi cho khách không. Cập nhật sơ đồ chỗ ngồi nếu có thể.

    :param seats: dict - dict sơ đồ chỗ ngồi.
    :param guests: list - khách vãng lai
    :return: dict - sơ đồ chỗ ngồi đã được cập nhật với các chỗ trống đã được lấp đầy.
    """

    curr_empty_seats = current_empty_seat_capacity(seats)
    empty_seat_list = find_all_available_seats(seats)

    if len(guests) <= curr_empty_seats:
        for index, _ in enumerate(guests):
            seats[empty_seat_list[index]] = guests[index]

    return seats


def empty_seats(seats, seat_numbers):
    """Xoá thông tin đặt chỗ trước đó của các ghế được liệt kê.

    :param seats: dict - dict sơ đồ chỗ ngồi.
    :param seat_numbers: list - danh sách số ghế cần giải phóng hoặc làm trống.
    :return: dict sơ đồ chỗ ngồi đã được cập nhật.
    """

    for seat in seat_numbers:
        seats[seat] = None

    return seats