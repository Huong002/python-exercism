"""Các hàm giúp người lái đầu máy theo dõi đoàn tàu."""


def get_list_of_wagons(*args):
    """Trả về một list các toa tàu từ số lượng tuỳ ý các mã toa.

    Parameters:
        Số lượng tuỳ ý các mã toa tàu, đã được unpacking.

    Returns:
        list: Một list các mã toa tàu.
    """

    return list(args)


def fix_list_of_wagons(each_wagons_id, missing_wagons):
    """Sửa lại list các toa tàu.

    Parameters:
        each_wagons_id (list[int]): list các toa tàu.
        missing_wagons (list[int]): list các toa tàu còn thiếu.

    Returns:
        list[int]: list các toa tàu đã được sửa đúng.
    """

    first, second, locomotive, *rest = each_wagons_id

    return [locomotive, *missing_wagons, *rest, first, second]


def add_missing_stops(route, **kwargs):
    """Thêm các điểm dừng còn thiếu vào dict tuyến đường.

    Parameters:
        route (dict): dict thông tin tuyến đường.
        (dict): Số lượng tuỳ ý các điểm dừng.

    Returns:
        dict: dict tuyến đường đã được cập nhật.
    """

    return {**route, "stops": list(kwargs.values())}


def extend_route_information(route, more_route_information):
    """Mở rộng thông tin tuyến đường bằng more_route_information.

    Parameters:
        route (dict): Thông tin tuyến đường.
        more_route_information (dict): Thông tin tuyến đường bổ sung.

    Returns:
        dict: Thông tin tuyến đường đã được mở rộng.
    """

    return {**route, **more_route_information}


def fix_wagon_depot(wagons_rows):
    """Sửa lại list các hàng toa tàu.

    Parameters:
        wagons_rows (list[list[tuple]]): list các hàng toa tàu.

    Returns:
        list[list[tuple]]: list các hàng toa tàu.
    """

    [*row_one], [*row_two], [*row_three] = zip(*wagons_rows)

    return [row_one, row_two, row_three]
