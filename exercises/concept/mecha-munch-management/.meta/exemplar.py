"""Các hàm quản lý các mặt hàng trong giỏ mua sắm của người dùng."""


def add_item(current_cart, items_to_add):
    """Thêm mặt hàng vào giỏ mua sắm.

    Parameters:
        current_cart (dict): Giỏ mua sắm hiện tại.
        items_to_add (iterable): Các mặt hàng cần thêm vào giỏ.

    Returns:
        dict: dict giỏ hàng người dùng đã được cập nhật.
    """

    for item in items_to_add:
        current_cart.setdefault(item, 0)
        current_cart[item] += 1

    return current_cart


def read_notes(notes):
    """Tạo giỏ hàng người dùng từ một ghi chú khả lặp (*iterable*).

    Parameters:
        notes (iterable): Nhóm các mặt hàng cần thêm vào giỏ.

    Returns:
        dict: Một dict giỏ mua sắm của người dùng.
    """

    return dict.fromkeys(notes, 1)


def update_recipes(ideas, recipe_updates):
    """Cập nhật dict ý tưởng công thức nấu ăn.

    Parameters:
        ideas (dict): dict "ý tưởng công thức".
        recipe_updates (iterable): Các bản cập nhật cho mục ý tưởng.

    Returns:
        dict: dict "ý tưởng công thức" đã được cập nhật.
    """

    ideas.update(recipe_updates)
    return ideas


def sort_entries(cart):
    """Sắp xếp giỏ mua sắm của người dùng theo thứ tự bảng chữ cái.

    Parameters:
        cart (dict): dict giỏ mua sắm của người dùng.

    Returns:
        dict: Giỏ mua sắm của người dùng đã được sắp xếp theo thứ tự bảng chữ cái.
    """

    return dict(sorted(cart.items()))


def send_to_store(cart, aisle_mapping):
    """Kết hợp đơn hàng của người dùng với thông tin lối đi và bảo quản lạnh.

    Parameters:
        cart (dict): dict giỏ mua sắm của người dùng.
        aisle_mapping (dict): dict thông tin lối đi và bảo quản lạnh.

    Returns:
        dict: dict xử lý đơn hàng sẵn sàng gửi tới cửa hàng.
    """

    fulfillment_cart = {}

    for key in cart.keys():
        fulfillment_cart[key] = [cart[key]] + aisle_mapping[key]

    return dict(sorted(fulfillment_cart.items(), reverse=True))


def update_store_inventory(fulfillment_cart, store_inventory):
    """Cập nhật mức tồn kho của cửa hàng theo đơn đặt hàng của người dùng.

    Parameters:
        fulfillment cart (dict): Giỏ xử lý đơn hàng cần gửi tới cửa hàng.
        store_inventory (dict): Hàng tồn kho hiện có của cửa hàng.

    Returns:
        dict: store_inventory đã được cập nhật.
    """

    for key, values in fulfillment_cart.items():
        store_inventory[key][0] = store_inventory[key][0] - values[0]
        if store_inventory[key][0] == 0:
            store_inventory[key][0] = 'Out of Stock'

    return store_inventory
