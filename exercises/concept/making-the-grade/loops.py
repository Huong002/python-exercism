"""Các hàm tổ chức và tính toán điểm thi của học sinh."""


def round_scores(student_scores):
    """Làm tròn tất cả điểm học sinh được cung cấp.

    Parameters:
        student_scores (list[float]): Điểm thi của học sinh.

    Returns:
        list[int]: Điểm học sinh đã được *làm tròn* đến giá trị số nguyên gần nhất.
    """

    pass


def count_failed_students(student_scores):
    """Đếm số học sinh trượt trong nhóm được cung cấp.

    Parameters:
        student_scores (list[int]): Điểm học sinh dưới dạng int.

    Returns:
        int: Số lượng điểm học sinh từ 40 trở xuống.
    """

    pass


def above_threshold(student_scores, threshold):
    """Xác định có bao nhiêu điểm học sinh được cung cấp thuộc nhóm 'tốt nhất' dựa trên ngưỡng đã cho.

    Parameters:
        student_scores (list[int]): Điểm số nguyên.
        threshold (int): Ngưỡng cần vượt qua để được xem là điểm "tốt nhất".

    Returns:
        list[int]: Các điểm số nguyên bằng hoặc cao hơn ngưỡng "tốt nhất".
    """

    pass


def letter_grades(highest):
    """Tạo một list các ngưỡng điểm dựa trên điểm cao nhất được cung cấp.

    Parameters:
        highest (int): Giá trị của điểm thi cao nhất.

    Returns:
        list[int]: Điểm ngưỡng dưới cho mỗi khoảng điểm chữ từ D đến A.

        Ví dụ, khi điểm cao nhất là 100 và điểm trượt là <= 40,
        kết quả sẽ là [41, 56, 71, 86]:
            41 <= "D" <= 55
            56 <= "C" <= 70
            71 <= "B" <= 85
            86 <= "A" <= 100
    """

    pass


def student_ranking(student_scores, student_names):
    """Sắp xếp thông tin thứ hạng, tên và điểm của học sinh theo thứ tự giảm dần.

    Parameters:
        student_scores (list): Điểm số theo thứ tự giảm dần.
        student_names (list[str]): Tên học sinh theo điểm thi giảm dần.

    Returns:
        list[str]: Các chuỗi theo định dạng ["<rank>. <student name>: <score>"].
    """

    pass


def perfect_score(student_info):
    """Tạo một list chứa tên và điểm của học sinh đầu tiên đạt điểm tuyệt đối trong kỳ thi.

    Parameters:
        student_info (list[list[str, int]]): List gồm các list [<student name>, <score>].

    Returns:
        list: Phần tử `[<student name>, 100]` đầu tiên tìm thấy HOẶC `[]` nếu không có học sinh nào đạt 100 điểm.
    """

    pass
