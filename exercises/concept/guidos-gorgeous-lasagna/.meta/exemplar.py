"""Các hàm được dùng để chuẩn bị món lasagna tuyệt hảo của Guido.

Tìm hiểu về Guido, người tạo ra ngôn ngữ Python: https://en.wikipedia.org/wiki/Guido_van_Rossum
"""

# time the lasagna should be in the oven according to the cookbook.
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2


def bake_time_remaining(elapsed_bake_time):
    """Tính thời gian nướng còn lại.

    Parameters:
        elapsed_bake_time (int): Thời gian nướng đã trôi qua.

    Returns:
        int: Thời gian nướng còn lại (tính bằng phút) được suy ra từ 'EXPECTED_BAKE_TIME'.

    Hàm nhận số phút thực tế mà món lasagna đã ở trong lò làm
    đối số (*argument*) và trả về số phút món lasagna còn cần nướng thêm
    dựa trên `EXPECTED_BAKE_TIME`.
    """

    return EXPECTED_BAKE_TIME - elapsed_bake_time


def preparation_time_in_minutes(number_of_layers):
    """Tính thời gian chuẩn bị.

    Parameters:
        number_of_layers(int): Số lớp lasagna đã làm.

    Returns:
        int: Tổng thời gian chuẩn bị (tính bằng phút), dựa trên 2 phút cho mỗi lớp được thêm vào.

    Hàm này nhận một số nguyên biểu diễn số lớp được thêm vào món ăn,
    và tính thời gian chuẩn bị theo mức 2 phút cho mỗi lớp.

    """

    return number_of_layers * PREPARATION_TIME


def elapsed_time_in_minutes(number_of_layers, elapsed_bake_time):
    """Tính tổng thời gian đã trôi qua.

    Parameters:
        number_of_layers (int): Số lớp trong món lasagna.
        elapsed_bake_time (int): Thời gian nướng đã trôi qua.

    Returns:
        int: Tổng thời gian đã trôi qua (tính bằng phút) gồm chuẩn bị + nướng.

    Hàm này nhận hai số nguyên biểu diễn số lớp lasagna và
    thời gian đã nướng, rồi tính tổng số phút đã trôi qua khi chế biến
    món lasagna.

    """

    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time