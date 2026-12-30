def new_seating_chart(size=22):
    """Tạo sơ đồ chỗ ngồi mới.

    :param size: int - số lượng chỗ ngồi trong sơ đồ. Mặc định là 22.
    :return: dict - chứa số chỗ ngồi được chỉ định cùng các giá trị giữ chỗ.
    """

    pass


def arrange_reservations(guest_list):
    """Xếp khách vào chỗ ngồi.

    :param guest_list: list - danh sách tên khách đã đặt chỗ.
    :return: dict - dict có kích thước mặc định với khách đã được xếp chỗ
             và các giá trị giữ chỗ cho những chỗ còn trống.
    """

    pass


def find_all_available_seats(seats):
    """Tìm và trả về số thứ tự của các chỗ ngồi chưa được xếp khách.

    :param seats: dict - sơ đồ chỗ ngồi.
    :return: list - danh sách số thứ tự chỗ ngồi còn trống có thể đặt.
    """

    pass


def current_empty_seat_capacity(seats):
    """Tìm số lượng chỗ ngồi hiện đang trống.

    :param seats: dict - dict các chỗ ngồi đã đặt.
    :return: int - số lượng chỗ ngồi đang trống.
    """

    pass


def accommodate_waiting_guests(seats, guests):
    """Kiểm tra xem có thể sắp xếp chỗ cho khách hay không. Cập nhật sơ đồ chỗ ngồi nếu có thể.

    :param seats: dict - dict sơ đồ chỗ ngồi.
    :param guests: list - danh sách khách vãng lai.
    :return: dict - sơ đồ chỗ ngồi đã cập nhật sau khi điền vào các chỗ trống.
    """

    pass


def empty_seats(seats, seat_numbers):
    """Xoá thông tin đặt chỗ trước đó của các chỗ ngồi được liệt kê.

    :param seats: dict - dict sơ đồ chỗ ngồi.
    :param seat_numbers: list - danh sách số thứ tự chỗ ngồi cần giải phóng hoặc làm trống.
    :return: dict sơ đồ chỗ ngồi đã được cập nhật.
    """

    pass