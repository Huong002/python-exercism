from enum import Enum


class LogLevel(Enum):
    """Biểu diễn các mức độ log khác nhau bằng mã đầy đủ của chúng."""

    pass


def parse_log_level(message):
    """Trả về enum mức độ cho thông điệp log.

    :param message: thông điệp log (chuỗi)
    :return: enum - 'LogLevel.<level>'. Trả về 'LogLevel.Unknown' nếu mức độ nghiêm trọng không xác định được truyền vào.
    """

    pass


def convert_to_short_log(log_level, message):
    """Chuyển đổi một thông điệp log sang định dạng ngắn hơn của nó.

    :param log_level: enum - 'LogLevel.<level>' ví dụ 'LogLevel.Error'
    :param message: str - thông điệp log
    :return: enum - 'LogLevelInt.<value>` ví dụ 'LogLevelInt.5'
    """

    pass


def get_warn_alias():
    """Trả về enum cho LogLevel.Warning.

    :return: enum - 'LogLevel'.<alias>'
    """

    pass


def get_members():
    """Trả về tất cả các thành viên của enum.

    :return: list of tuples - [(name1, value1), (name2, value2)]
    """

    pass
