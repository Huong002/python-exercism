class BufferFullException(BufferError):
    """Ngoại lệ được phát sinh khi CircularBuffer đã đầy.

    message: lời giải thích cho lỗi.

    """
    def __init__(self, message):
        pass


class BufferEmptyException(BufferError):
    """Ngoại lệ được phát sinh khi CircularBuffer rỗng.

    message: lời giải thích cho lỗi.

    """
    def __init__(self, message):
        pass


class CircularBuffer:
    def __init__(self, capacity):
        pass

    def read(self):
        pass

    def write(self, data):
        pass

    def overwrite(self, data):
        pass

    def clear(self):
        pass
