"""Các hàm giúp Azara và Rui tìm kho báu cướp biển."""


def get_coordinate(record):
    """Trả về giá trị toạ độ từ một tuple chứa tên kho báu và toạ độ kho báu.

    Parameters:
        record (tuple): Một cặp (treasure, coordinate).

    Returns:
        str: Toạ độ bản đồ được trích xuất.
    """

    return record[1]


def convert_coordinate(coordinate):
    """Tách toạ độ đã cho thành tuple chứa từng thành phần riêng lẻ.

    Parameters:
        coordinate (str): Một chuỗi toạ độ bản đồ.

    Returns:
        tuple: Chuỗi toạ độ được tách thành từng thành phần riêng lẻ.
    """

    return tuple(coordinate)


def compare_records(azara_record, rui_record):
    """So sánh hai loại bản ghi và xác định xem toạ độ của chúng có khớp nhau không.

    Parameters:
        azara_record (tuple): Một cặp (treasure, coordinate).
        rui_record (tuple): Một bộ ba (location, tuple(coordinate_1, coordinate_2), quadrant).

    Returns:
        bool: Các toạ độ có khớp nhau không?
    """

    return convert_coordinate(azara_record[1]) in rui_record


def create_record(azara_record, rui_record):
    """Kết hợp hai loại bản ghi (nếu có thể) và tạo một nhóm bản ghi kết hợp.

    Parameters:
        azara_record (tuple): Một cặp (treasure, coordinate).
        rui_record (tuple): Một bộ ba (location, coordinate, quadrant).

    Returns:
        tuple or str: Bản ghi kết hợp (nếu tương thích), hoặc chuỗi "not a match" (nếu không tương thích).
    """

    result = "not a match"

    if compare_records(azara_record, rui_record):
        result = azara_record + rui_record

    return result


def clean_up(combined_record_group):
    """Làm sạch một nhóm bản ghi kết hợp thành chuỗi nhiều dòng gồm các bản ghi đơn.

    Parameters:
        combined_record_group (tuple): Mọi thứ từ cả hai người tham gia.

    Returns:
        str: Mọi thứ đã được "làm sạch", các toạ độ và thông tin thừa đã được loại bỏ.

    Note:
        Giá trị trả về là một chuỗi nhiều dòng với các mục phân cách bằng ký tự xuống dòng.
        (xem HINTS.md để biết ví dụ).

    """

    report = ""

    for item in combined_record_group:
        report += f"{(item[0], item[2], item[3], item[4])}\n"

    return report
