# subclassing the built-in ValueError to create MeetupDayException
class MeetupDayException(ValueError):
    """Ngoại lệ (*exception*) được ném ra khi thứ trong tuần và thứ tự lần xuất hiện của Meetup không tạo thành ngày hợp lệ.

    message: giải thích về lỗi.

    """
    def __init__(self):
        pass


def meetup(year, month, week, day_of_week):
    pass