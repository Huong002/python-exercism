"""Các hàm nhằm ngăn chặn sự cố nóng chảy hạt nhân."""


def is_criticality_balanced(temperature, neutrons_emitted):
    """Kiểm tra xem trạng thái tới hạn có cân bằng hay không.

    Parameters:
        temperature (int or float): Giá trị nhiệt độ tính bằng kelvin.
        neutrons_emitted (int or float): Số neutron phát ra mỗi giây.

    Returns:
        bool: Trạng thái tới hạn có cân bằng không?

    Note:
        Một lò phản ứng được xem là cân bằng về trạng thái tới hạn nếu thoả mãn các điều kiện sau:
            - Nhiệt độ nhỏ hơn 800 K.
            - Số neutron phát ra mỗi giây lớn hơn 500.
            - Tích của nhiệt độ và số neutron phát ra mỗi giây nhỏ hơn 500000.

    """

    output = temperature * neutrons_emitted
    balanced = False

    if (temperature < 800 and neutrons_emitted > 500) and output < 500000:
        balanced = True

    return balanced


def reactor_efficiency(voltage, current, theoretical_max_power):
    """Đánh giá vùng hiệu suất của lò phản ứng.

    Parameters:
        voltage (int or float): Giá trị điện áp.
        current (int or float): Giá trị dòng điện.
        theoretical_max_power (int or float): Mức công suất tương ứng với hiệu suất 100%.

    Returns:
        str: Một trong các giá trị ('green', 'orange', 'red', hoặc 'black').

    Note:
        Hiệu suất có thể được chia thành 4 dải:
            1. green -> hiệu suất từ 80% trở lên,
            2. orange -> hiệu suất nhỏ hơn 80% nhưng ít nhất 60%,
            3. red -> hiệu suất dưới 60% nhưng vẫn từ 30% trở lên,
            4. black -> hiệu suất dưới 30%.

        Giá trị phần trăm được tính theo công thức
        (công suất phát ra / công suất tối đa lý thuyết) * 100
        trong đó công suất phát ra = voltage * current
    """

    generated_power = voltage * current
    percentage_range = (generated_power / theoretical_max_power) * 100

    if 80 <= percentage_range <= 100:
        efficiency_level = 'green'
    elif 60 <= percentage_range < 80:
        efficiency_level = 'orange'
    elif 30 <= percentage_range < 60:
        efficiency_level = 'red'
    else:
        efficiency_level = 'black'

    return efficiency_level


def fail_safe(temperature, neutrons_produced_per_second, threshold):
    """Đánh giá và trả về mã trạng thái cho lò phản ứng.

    Parameters:
        temperature (int or float): Giá trị nhiệt độ tính bằng kelvin.
        neutrons_produced_per_second (int or float): Thông lượng neutron.
        threshold (int or float): Ngưỡng phân loại trạng thái.

    Returns:
        str: Một trong các giá trị ('LOW', 'NORMAL', 'DANGER').

    Note:
        1. 'LOW' -> `temperature * neutrons per second` < 90% của `threshold`
        2. 'NORMAL' -> `temperature * neutrons per second` trong khoảng +/- 10% của `threshold`
        3. 'DANGER' -> `temperature * neutrons per second` không nằm trong các khoảng nêu trên
    """

    output = temperature * neutrons_produced_per_second
    operational_percentage = (output / threshold) * 100

    if operational_percentage < 90:
        status_code = 'LOW'
    elif operational_percentage <= 110:
        status_code = 'NORMAL'
    else:
        status_code = 'DANGER'

    return status_code
