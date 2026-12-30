"""Lời giải mẫu cho bài tập Ellen's Alien Game."""


class Alien:
    """Tạo một đối tượng Alien với vị trí x_coordinate và y_coordinate.

    Attributes:
        (class) total_aliens_created (int): Tổng số thực thể Alien đã tạo.
        x_coordinate (int): Vị trí trên trục x.
        y_coordinate (int): Vị trí trên trục y.
        health (int): Số điểm máu.

    Methods:
        hit(): Giảm máu của Alien đi một điểm.
        is_alive(): Trả về giá trị bool cho biết Alien còn sống không (nếu health > 0).
        teleport(new_x_coordinate, new_y_coordinate): Di chuyển đối tượng Alien đến toạ độ mới.
        collision_detection(other): Phần triển khai chưa xác định.

    """

    total_aliens_created = 0

    def __init__(self, x_coordinate, y_coordinate):
        """Khởi tạo một đối tượng Alien mới và tăng total_aliens_created thêm 1.

        Parameters:
            x_coordinate (int): Vị trí trên trục x.
            y_coordinate (int): Vị trí trên trục y.
            health (int): Số điểm máu.

        Attributes:
            x_coordinate (int): Vị trí trên trục x.
            y_coordinate (int): Vị trí trên trục y.
            health (int): Số điểm máu. Mặc định là 3.

        Returns:
            Alien (Alien Object): Alien mới.
        """

        Alien.total_aliens_created += 1

        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.health = 3

    def hit(self):
        """Giảm máu của Alien đi 1.

        Returns:
            None
        """

        #There are two valid interpretations for this method/task.
        #The one below, and `self.health = max(0, self.health - 1)`
        #The tests for this task reflect this ambiguity.
        self.health -= 1

    def is_alive(self):
        """Trả về trạng thái Alien còn sống hay không.

        Returns:
            bool: Alien còn sống không?
        """

        return self.health > 0

    def teleport(self, new_x_coordinate, new_y_coordinate):
        """Thay đổi vị trí của Alien.

        Parameters:
            new_x_coordinate (int): Vị trí mới trên trục x.
            new_y_coordinate (int): Vị trí mới trên trục y.

        Returns:
            None
        """

        self.x_coordinate = new_x_coordinate
        self.y_coordinate = new_y_coordinate

    def collision_detection(self, other):
        """Phát hiện va chạm với một Alien khác.

        Parameters:
            other (object): Đối tượng Alien khác.

        Returns:
            None
        """

        pass


def new_aliens_collection(positions):
    """Tạo một list các thực thể Alien từ một list các tuple toạ độ.

    Parameters:
        positions (list[tuple]): list các toạ độ (x, y) dạng tuple.

    Returns:
        list[object]: list các đối tượng Alien.
     """

    return [Alien(position[0], position[1]) for position in positions]
