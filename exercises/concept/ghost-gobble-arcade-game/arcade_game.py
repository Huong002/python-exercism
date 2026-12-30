"""Các hàm để cài đặt luật chơi của trò chơi arcade kinh điển Pac-Man."""


def eat_ghost(power_pellet_active, touching_ghost):
    """Xác minh rằng Pac-Man có thể ăn ma nếu đang được tăng sức mạnh nhờ viên sức mạnh.

    Parameters:
        power_pellet_active (bool): Người chơi có đang sở hữu viên sức mạnh còn hiệu lực không?
        touching_ghost (bool): Người chơi có đang chạm vào ma không?

    Returns:
        bool: Có thể ăn ma hay không?

    """

    pass


def score(touching_power_pellet, touching_dot):
    """Xác minh rằng Pac-Man đã ghi điểm khi ăn một viên sức mạnh hoặc một chấm.

    Parameters:
        touching_power_pellet (bool): Người chơi có đang chạm vào viên sức mạnh không?
        touching_dot (bool): Người chơi có đang chạm vào chấm không?

    Returns:
        bool: Người chơi đã ghi điểm hay chưa?

    """

    pass


def lose(power_pellet_active, touching_ghost):
    """Kích hoạt kết thúc vòng lặp trò chơi (GAME OVER) khi Pac-Man chạm vào ma mà không có viên sức mạnh.

    Parameters:
        power_pellet_active (bool): Người chơi có đang sở hữu viên sức mạnh còn hiệu lực không?
        touching_ghost (bool): Người chơi có đang chạm vào ma không?

    Returns:
        bool: Người chơi đã thua trò chơi chưa?
    """

    pass


def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    """Kích hoạt sự kiện chiến thắng khi tất cả các chấm đã được ăn hết.

    Parameters:
        has_eaten_all_dots (bool): Người chơi đã "ăn" hết tất cả các chấm chưa?
        power_pellet_active (bool): Người chơi có đang sở hữu viên sức mạnh còn hiệu lực không?
        touching_ghost (bool): Người chơi có đang chạm vào ma không?

    Returns:
        bool: Người chơi đã thắng trò chơi chưa?
    """

    pass
