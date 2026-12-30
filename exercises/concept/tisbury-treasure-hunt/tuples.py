"""Các hàm giúp Azara và Rui tìm kho báu cướp biển."""


def get_coordinate(record):
    """Trả về giá trị toạ độ từ một tuple chứa tên kho báu và toạ độ kho báu.

    Parameters:
        record (tuple): Một cặp (treasure, coordinate).

    Returns:
        str: Toạ độ bản đồ đã trích xuất.
    """

    pass


def convert_coordinate(coordinate):
    """Tách toạ độ đã cho thành tuple chứa các thành phần riêng lẻ của nó.

    Parameters:
        coordinate (str): Một chuỗi toạ độ bản đồ.

    Returns:
        tuple: Chuỗi toạ độ được tách thành các thành phần riêng lẻ.
    """

    pass


def compare_records(azara_record, rui_record):
    """So sánh hai loại bản ghi và xác định xem toạ độ của chúng có khớp nhau hay không.

    Parameters:
        azara_record (tuple): Một cặp (treasure, coordinate).
        rui_record (tuple): Một bộ ba (location, tuple(coordinate_1, coordinate_2), quadrant).

    Returns:
        bool: Hai toạ độ có khớp nhau không?
    """

    pass


def create_record(azara_record, rui_record):
    """Kết hợp hai loại bản ghi (nếu có thể) và tạo thành một nhóm bản ghi kết hợp.

    Parameters:
        azara_record (tuple): Một cặp (treasure, coordinate).
        rui_record (tuple): Một bộ ba (location, coordinate, quadrant).

    Returns:
        tuple or str: Bản ghi kết hợp (nếu tương thích), hoặc chuỗi "not a match" (nếu không tương thích).
    """

    pass


def clean_up(combined_record_group):
    """Làm sạch một nhóm bản ghi kết hợp thành chuỗi nhiều dòng gồm các bản ghi đơn lẻ.

    Parameters:
        combined_record_group (tuple): Toàn bộ dữ liệu từ cả hai người tham gia.

    Returns:
        str: Toàn bộ dữ liệu đã được "làm sạch", các toạ độ và thông tin dư thừa đã bị loại bỏ.

    Note:
        Giá trị trả về là một chuỗi nhiều dòng với các mục được phân tách bằng ký tự xuống dòng.
        (xem HINTS.md để biết ví dụ).

    """

    pass
