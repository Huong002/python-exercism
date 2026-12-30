
class Board:
    """Đếm lãnh thổ của mỗi người chơi trong trò chơi cờ vây Go

    Args:
        board (list[str]): Bàn cờ Go hai chiều
    """

    def __init__(self, board):
        pass

    def territory(self, x, y):
        """Tìm chủ sở hữu và các lãnh thổ khi cho một toạ độ trên
           bàn cờ

        Args:
            x (int): Cột trên bàn cờ
            y (int): Hàng trên bàn cờ

        Returns:
            (str, set): Một tuple, phần tử đầu tiên là chủ sở hữu
                        của vùng đó. Một trong "W", "B", "". Phần tử
                        thứ hai là một set các toạ độ biểu diễn
                        lãnh thổ của chủ sở hữu.
        """
        pass

    def territories(self):
        """Tìm chủ sở hữu và các lãnh thổ trên toàn bộ bàn cờ

        Args:
            none

        Returns:
            dict(str, set): Một dict có khoá là chủ sở hữu,
                        tức là "W", "B", "". Giá trị là một set
                        các toạ độ thuộc quyền sở hữu của người chơi đó.
        """
        pass