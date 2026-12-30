from enum import Enum


class LogLevel(Enum):
    """Biểu diễn các mức độ log khác nhau bằng mã đầy đủ."""

    TRACE = 'TRC'
    DEBUG = 'DBG'
    INFO = 'INF'
    WARNING = 'WRN'
    WARN = 'WRN'
    ERROR = 'ERR'
    FATAL = 'FTL'
    UNKNOWN = 'UKN'


class LogLevelInt(Enum):
    """Biểu diễn các mức độ log khác nhau bằng mã ngắn."""

    TRACE = 0
    DEBUG = 1
    INFO = 4
    WARNING = 5
    WARN = 5
    ERROR = 6
    FATAL = 7
    UNKNOWN = 42


def parse_log_level(message):
    """Trả về enum mức độ cho thông điệp log.

    :param message: thông điệp log (chuỗi)
    :return: enum - 'LogLevel.<level>'. Trả về 'LogLevel.Unknown' nếu mức độ không xác định được truyền vào.
    """

    str_split = message.split(':')
    lvl = str_split[0][1:-1]
    if lvl in [level.value for level in LogLevel]:
        return LogLevel(lvl)
    return LogLevel('UKN')


def convert_to_short_log(log_level, message):
    """Chuyển đổi thông điệp log sang định dạng ngắn hơn.

    :param log_level: enum - 'LogLevel.<level>' ví dụ: 'LogLevel.Error'
    :param message: str - thông điệp log
    :return: enum - 'LogLevelInt.<value>' ví dụ: 'LogLevelInt.5'
    """

    return f'{LogLevelInt[log_level.name].value}:{message}'


def get_warn_alias():
    """Trả về enum cho LogLevel.Warning.

    :return: enum - 'LogLevel'.<alias>'
    """

    return LogLevel('WRN')


def get_members():
    """Trả về tất cả các thành viên của enum.

    :return: list các tuple - [(name1, value1), (name2, value2)]
    """

    out_list = []
    for member in LogLevel:
        out_list.append((member.name, member.value))
    return out_list