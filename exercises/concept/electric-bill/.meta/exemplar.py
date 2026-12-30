"""Các hàm giúp công ty tính toán lượng điện năng tiêu thụ."""


def get_extra_hours(hours):
    """Trả về số giờ.

    :param: hours: int - số giờ.
    :return: int - số giờ "phụ thêm".
    """

    return (hours + 3) % 24


def get_kW_amount(watts):
    """Trả về giá trị kW từ lượng watt cho trước.

    :param: watts: int - lượng watt.
    :return: float - giá trị kW.
    """

    # rounds to one decimal place here
    return round(watts / 1000, 1)


def get_kwh_amount(watts):
    """Trả về lượng kWh từ lượng watt và số giờ cho trước.

    :param: watts: int - lượng watt.
    :return: int - lượng kilowatt giờ (kWh).
    """
    return get_kW_amount(watts) // 3600


def get_efficiency(power_factor):
    """Trả về hiệu suất được tính từ hệ số công suất.

    :param: power_factor: float.
    :return: float - hiệu suất.
    """
    return power_factor / 100


def get_cost(watts, power_factor, price):
    """Tính chi phí từ giá trị kWh, hiệu suất và đơn giá cho trước.

    :param: watts: int - giá trị watt.
    :param: power_factor: float - hiệu suất.
    :param: price: float - đơn giá mỗi kWh.
    :return: float - chi phí cho lượng kWh.
    """
    return price * (get_kwh_amount(watts) / get_efficiency(power_factor))
