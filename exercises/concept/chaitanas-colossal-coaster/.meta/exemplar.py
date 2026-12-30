"""Các hàm để quản lý và sắp xếp hàng đợi tại tàu lượn siêu tốc của Chaitana."""


def add_me_to_the_queue(express_queue, normal_queue, ticket_type, person_name):
    """Thêm một người vào hàng đợi 'express' hoặc 'normal' tuỳ theo loại vé.

    Parameters:
        express_queue (list): Danh sách tên trong hàng đợi nhanh (Fast-track).
        normal_queue (list): Danh sách tên trong hàng đợi thường.
        ticket_type (int): Loại vé. 1 = express, 0 = normal.
        person_name (str): Tên của người cần thêm vào hàng đợi.

    Returns:
        list: Hàng đợi (đã cập nhật) mà tên đã được thêm vào.
    """

    result = express_queue if ticket_type == 1 else normal_queue
    result.append(person_name)
    return result


def find_my_friend(queue, friend_name):
    """Tìm kiếm một tên trong hàng đợi và trả về vị trí (chỉ số) của người đó.

    Parameters:
        queue (list): Danh sách tên trong hàng đợi.
        friend_name (str): Tên người bạn cần tìm.

    Returns:
        int: Chỉ số nơi tìm thấy tên người bạn.
    """

    return queue.index(friend_name)


def add_me_with_my_friends(queue, index, person_name):
    """Chèn tên người đến muộn vào một chỉ số cụ thể trong hàng đợi.

    Parameters:
        queue (list): Danh sách tên trong hàng đợi.
        index (int): Chỉ số nơi cần thêm tên mới.
        person_name (str): Tên cần thêm.

    Returns:
        list: Hàng đợi đã cập nhật với tên mới.
    """

    queue.insert(index, person_name)
    return queue


def remove_the_mean_person(queue, person_name):
    """Xoá người xấu tính khỏi hàng đợi theo tên đã cung cấp.

    Parameters:
        queue (list): Danh sách tên trong hàng đợi.
        person_name (str): Tên của người xấu tính.

    Returns:
        list: Hàng đợi đã cập nhật sau khi xoá tên người xấu tính.
    """

    queue.remove(person_name)
    return queue


def how_many_namefellows(queue, person_name):
    """Đếm số lần tên đã cung cấp xuất hiện trong hàng đợi.

    Parameters:
        queue (list): Danh sách tên trong hàng đợi.
        person_name (str): Tên bạn muốn đếm hoặc theo dõi.

    Returns:
        int: Số lần tên đó xuất hiện trong hàng đợi.
    """

    return queue.count(person_name)


def remove_the_last_person(queue):
    """Xoá người ở chỉ số cuối cùng khỏi hàng đợi và trả về tên của họ.

    Parameters:
        queue (list): Danh sách tên trong hàng đợi.

    Returns:
        str: Tên đã bị xoá khỏi cuối hàng đợi.
    """

    return queue.pop()


def sorted_names(queue):
    """Sắp xếp các tên trong hàng đợi theo thứ tự bảng chữ cái và trả về kết quả.

    Parameters:
        queue (list): Danh sách tên trong hàng đợi.

    Returns:
        list: Một bản sao của hàng đợi đã được sắp xếp theo thứ tự bảng chữ cái.
    """

    new_queue = queue[:]
    new_queue.sort()
    return new_queue
