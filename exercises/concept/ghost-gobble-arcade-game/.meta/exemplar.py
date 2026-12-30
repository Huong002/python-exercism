"""Các hàm để triển khai luật chơi của trò chơi arcade cổ điển Pac-Man."""


def eat_ghost(power_pellet_active, touching_ghost):
    """Kiểm tra xem Pac-Man có thể ăn ma khi đang có hiệu lực của viên năng lượng hay không.

    Parameters:
        power_pellet_active (bool): Người chơi có đang kích hoạt viên năng lượng không?
        touching_ghost (bool): Người chơi có đang chạm vào ma không?

    Returns:
        bool: Có thể ăn ma hay không?

    """

    return power_pellet_active and touching_ghost


def score(touching_power_pellet, touching_dot):
    """Kiểm tra xem Pac-Man có ghi điểm khi ăn một viên năng lượng hoặc một chấm hay không.

    Parameters:
        touching_power_pellet (bool): Người chơi có đang chạm vào viên năng lượng không?
        touching_dot (bool): Người chơi có đang chạm vào một chấm không?

    Returns:
        bool: Người chơi đã ghi điểm hay chưa?

    """

    return touching_power_pellet or touching_dot


def lose(power_pellet_active, touching_ghost):
    """Kích hoạt kết thúc vòng lặp trò chơi (GAME OVER) khi Pac-Man chạm vào ma mà không có viên năng lượng.

    Parameters:
        power_pellet_active (bool): Người chơi có đang kích hoạt viên năng lượng không?
        touching_ghost (bool): Người chơi có đang chạm vào ma không?

    Returns:
        bool: Người chơi đã thua trò chơi hay chưa?
    """

    return not power_pellet_active and touching_ghost


def win(has_eaten_all_dots, power_pellet_active, touching_ghost):
    """Kích hoạt sự kiện chiến thắng khi toàn bộ các chấm đã được ăn hết.

    Parameters:
        has_eaten_all_dots (bool): Người chơi đã "ăn" hết tất cả các chấm chưa?
        power_pellet_active (bool): Người chơi có đang kích hoạt viên năng lượng không?
        touching_ghost (bool): Người chơi có đang chạm vào ma không?

    Returns:
        bool: Người chơi đã thắng trò chơi hay chưa?
    """

    return has_eaten_all_dots and not lose(power_pellet_active, touching_ghost)
