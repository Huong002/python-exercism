"""Các hàm theo dõi và thay đổi tồn kho."""


def create_inventory(items):
    """Tạo một dict để theo dõi số lượng (count) của từng phần tử trong list `items`.

    Parameters:
        items (list): Các mục để tạo tồn kho.

    Returns:
        dict: Từ điển tồn kho.
    """

    pass


def add_items(inventory, items):
    """Thêm hoặc tăng số lượng mục trong tồn kho bằng các phần tử từ `list` items.

    Parameters:
        inventory (dict): Từ điển tồn kho hiện có.
        items (list): List các mục cần cập nhật vào tồn kho.

    Returns:
        dict: Tồn kho đã được cập nhật với các mục mới.
    """

    pass


def decrement_items(inventory, items):
    """Giảm số lượng mục trong tồn kho bằng các phần tử từ list `items`.

    Parameters:
        inventory (dict): Từ điển tồn kho.
        items (list): List các mục cần giảm số lượng khỏi tồn kho.

    Returns:
        dict: Tồn kho đã được cập nhật sau khi giảm số lượng mục.
    """

    pass


def remove_item(inventory, item):
    """Xoá mục khỏi tồn kho nếu nó khớp với chuỗi `item`.

    Parameters:
        inventory (dict): Từ điển tồn kho.
        item (str): Mục cần xoá khỏi tồn kho.

    Returns:
        dict: Tồn kho đã được cập nhật sau khi xoá mục. Trả về tồn kho hiện tại nếu mục không khớp.
    """

    pass


def list_inventory(inventory):
    """Tạo một list chỉ chứa các cặp còn hàng (item_name, item_count > 0) trong tồn kho.

    Parameters:
        inventory (dict): Một từ điển tồn kho.

    Returns:
        list[tuple]: List các tuple (key, value) từ từ điển tồn kho.
    """

    pass
