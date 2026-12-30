"""Các hàm theo dõi và cập nhật hàng tồn kho."""


def create_inventory(items):
    """Tạo một dict theo dõi số lượng (count) của từng phần tử trong list `items`.

    Parameters:
        items (list): Các mặt hàng dùng để tạo kho hàng.

    Returns: 
        dict: dict kho hàng.
    """

    inventory = {}
    add_items(inventory, items)
    return inventory


def add_items(inventory, items):
    """Thêm hoặc tăng số lượng mặt hàng trong kho bằng các phần tử từ `list` items.

    Parameters:
        inventory (dict): dict kho hàng hiện có.
        items (list): list các mặt hàng dùng để cập nhật kho hàng.

    Returns: 
        dict: Kho hàng đã được cập nhật với các mặt hàng mới.
    """

    for item in items:
        inventory.setdefault(item, 0)
        inventory[item] += 1
    return inventory


def decrement_items(inventory, items):
    """Giảm số lượng mặt hàng trong kho bằng các phần tử từ list `items`.

    Parameters:
        inventory (dict): dict kho hàng.
        items (list): list các mặt hàng cần giảm số lượng trong kho.

    Returns: 
        dict: Kho hàng đã được cập nhật sau khi giảm số lượng mặt hàng.
    """

    for item in items:
        if item in inventory:
            inventory[item] = max(inventory[item] - 1, 0)
    return inventory


def remove_item(inventory, item):
    """Xoá mặt hàng khỏi kho nếu khớp với chuỗi `item`.

    Parameters:
        inventory (dict): dict kho hàng.
        item (str): Mặt hàng cần xoá khỏi kho.

    Returns: 
        dict: Kho hàng đã được cập nhật sau khi xoá mặt hàng. Trả về kho hàng hiện tại nếu mặt hàng không khớp.
    """

    if item in inventory:
        inventory.pop(item)
    return inventory


def list_inventory(inventory):
    """Tạo một list chỉ chứa các cặp (item_name, item_count > 0) hiện có trong kho.

    Parameters:
        inventory (dict): Một dict kho hàng.

    Returns: 
        list[tuple]: list các tuple khoá, giá trị từ dict kho hàng.
    """

    output = []
    for item in sorted(inventory.items()):
        if item[1] > 0:
            output.append(item)
    return output
