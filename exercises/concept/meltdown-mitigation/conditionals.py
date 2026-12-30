"""Các hàm giúp ngăn chặn sự cố tan chảy hạt nhân."""


def is_criticality_balanced(temperature, neutrons_emitted):
    """Xác minh trạng thái tới hạn có cân bằng hay không.

    Parameters:
        temperature (int or float): Giá trị nhiệt độ tính bằng kelvin.
        neutrons_emitted (int or float): Số lượng neutron phát ra mỗi giây.

    Returns:
        bool: Trạng thái tới hạn có cân bằng không?

    Note:
        Một lò phản ứng được coi là cân bằng tới hạn nếu thoả mãn các điều kiện sau:
            - Nhiệt độ nhỏ hơn 800 K.
            - Số lượng neutron phát ra mỗi giây lớn hơn 500.
            - Tích của nhiệt độ và số neutron phát ra mỗi giây nhỏ hơn 500000.

    """

    pass


def reactor_efficiency(voltage, current, theoretical_max_power):
    """Đánh giá vùng hiệu suất của lò phản ứng.

    Parameters:
        voltage (int or float): Giá trị điện áp.
        current (int or float): Giá trị cường độ dòng điện.
        theoretical_max_power (int or float): Mức công suất tương ứng với hiệu suất 100%.

    Returns:
        str: Một trong ('green', 'orange', 'red', hoặc 'black').

    Note:
        Hiệu suất có thể được chia thành 4 mức:
            1. green -> hiệu suất từ 80% trở lên,
            2. orange -> hiệu suất nhỏ hơn 80% nhưng ít nhất 60%,
            3. red -> hiệu suất dưới 60%, nhưng vẫn từ 30% trở lên,
            4. black -> hiệu suất nhỏ hơn 30%.

        Giá trị phần trăm được tính theo công thức
        (công suất phát ra / công suất tối đa lý thuyết)*100
        trong đó công suất phát ra = điện áp * dòng điện
    """

    pass


def fail_safe(temperature, neutrons_produced_per_second, threshold):
    """Đánh giá và trả về mã trạng thái cho lò phản ứng.

    Parameters:
        temperature (int or float): Giá trị nhiệt độ tính bằng kelvin.
        neutrons_produced_per_second (int or float): Thông lượng neutron.
        threshold (int or float): Ngưỡng cho từng mức phân loại.

    Returns:
        str: Một trong ('LOW', 'NORMAL', 'DANGER').

    Note:
        1. 'LOW' -> `temperature * neutrons per second` < 90% của `threshold`
        2. 'NORMAL' -> `temperature * neutrons per second` +/- 10% của `threshold`
        3. 'DANGER' -> `temperature * neutrons per second` không nằm trong các khoảng nêu trên
    """

    pass
