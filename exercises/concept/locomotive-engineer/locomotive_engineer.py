"""Các hàm giúp kỹ sư lái đầu máy theo dõi đoàn tàu."""


def get_list_of_wagons():
    """Trả về một list các toa tàu từ một số lượng tuỳ ý mã số toa tàu.

    Parameters:
        Một số lượng tuỳ ý mã số toa tàu, được unpacking.

    Returns:
        list: Một list các mã số toa tàu.
    """
    pass


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Sửa lại list các toa tàu.

    Parameters:
        each_wagons_id (list[int]): List các toa tàu.
        missing_wagons (list[int]): List các toa tàu bị thiếu.

    Returns:
        list[int]: List các toa tàu đã được sửa đúng.
    """
    pass


def add_missing_stops(route):
    """Thêm các điểm dừng bị thiếu vào dict tuyến đường.

    Parameters:
        route (dict): Dict chứa thông tin lộ trình.
        (dict): Một số lượng tuỳ ý các điểm dừng.

    Returns:
        dict: Từ điển tuyến đường đã được cập nhật.
    """
    pass


def extend_route_information(route, more_route_information):
    """Mở rộng thông tin tuyến đường bằng `more_route_information`.

    Parameters:
        route (dict): Thông tin tuyến đường.
        more_route_information (dict): Thông tin tuyến đường bổ sung.

    Returns:
        dict: Thông tin tuyến đường đã được mở rộng.
    """
    pass


def fix_wagon_depot(wagons_rows):
    """Sửa lại list các hàng toa tàu.

    Parameters:
        wagons_rows (list[list[tuple]]): List các hàng toa tàu.

    Returns:
        list[list[tuple]]: List các hàng toa tàu.
    """
    pass
