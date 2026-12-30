"""Các hàm tổ chức và tính toán điểm thi của học viên."""


def round_scores(student_scores):
    """Làm tròn tất cả điểm học viên được cung cấp.

    Parameters:
        student_scores (list[float]): Điểm thi của học viên.

    Returns:
        list[int]: Điểm học viên được *làm tròn* đến giá trị số nguyên gần nhất.
    """

    rounded = []
    while student_scores:
        rounded.append(round(student_scores.pop()))
    return rounded


def count_failed_students(student_scores):
    """Đếm số học viên thi trượt trong nhóm được cung cấp.

    Parameters:
        student_scores (list[int]): Điểm học viên dưới dạng số nguyên.

    Returns:
        int: Số lượng điểm học viên từ 40 trở xuống.
    """

    non_passing = 0
    for score in student_scores:
        if score <= 40:
            non_passing += 1
    return non_passing


def above_threshold(student_scores, threshold):
    """Xác định có bao nhiêu điểm học viên đạt mức 'tốt nhất' dựa trên ngưỡng được cung cấp.

    Parameters:
        student_scores (list[int]): Điểm số nguyên.
        threshold (int): Ngưỡng cần đạt để được xem là điểm "tốt nhất".

    Returns:
        list[int]: Các điểm số nguyên bằng hoặc lớn hơn ngưỡng "tốt nhất".
    """

    above = []

    for score in student_scores:
        if score >= threshold:
            above.append(score)
    return above


def letter_grades(highest):
    """Tạo list các ngưỡng điểm chữ dựa trên điểm cao nhất được cung cấp.

    Parameters:
        highest (int): Giá trị của điểm thi cao nhất.

    Returns:
        list[int]: Các điểm ngưỡng dưới cho từng khoảng điểm chữ từ D đến A.

        Ví dụ, khi điểm cao nhất là 100 và điểm trượt là <= 40,
        kết quả sẽ là [41, 56, 71, 86]:
            41 <= "D" <= 55
            56 <= "C" <= 70
            71 <= "B" <= 85
            86 <= "A" <= 100
    """

    increment = round((highest - 40) / 4)
    scores = []
    for score in range(41, highest, increment):
        scores.append(score)
    return scores


def student_ranking(student_scores, student_names):
    """Tổ chức thông tin thứ hạng, tên và điểm của học viên theo thứ tự giảm dần.

    Parameters:
        student_scores (list): Điểm theo thứ tự giảm dần.
        student_names (list[str]): Tên học viên theo điểm thi giảm dần.

    Returns:
        list[str]: Các chuỗi theo định dạng ["<rank>. <student name>: <score>"].
    """

    results = []
    for index, name in enumerate(student_names):
        rank_string = str(index + 1) + ". " + name + ": " + str(student_scores[index])
        results.append(rank_string)

    return results


def perfect_score(student_info):
    """Tạo list chứa tên và điểm của học viên đầu tiên đạt điểm tuyệt đối trong kỳ thi.

    Parameters:
        student_info (list[list[str, int]]): list gồm các list [<student name>, <score>].

    Returns:
        list: `[<student name>, 100]` đầu tiên tìm thấy HOẶC `[]` nếu không có học viên nào đạt 100 điểm.
    """

    result = []

    for item in student_info:
        if item[1] == 100:
            result = item
            break

    return result
