"""Các hàm tổng hợp món ăn và nguyên liệu cho công ty dịch vụ ăn uống."""


from sets_categories_data import (VEGAN,
                                  VEGETARIAN,
                                  KETO,
                                  PALEO,
                                  OMNIVORE,
                                  ALCOHOLS,
                                  SPECIAL_INGREDIENTS)


def clean_ingredients(dish_name, dish_ingredients):
    """Loại bỏ các phần tử trùng lặp trong `dish_ingredients`.

    Parameters:
        dish_name (str): Tên của món ăn.
        dish_ingredients (list): Các nguyên liệu của món ăn.

    Returns:
        tuple: Chứa (dish name, ingredient set).

    Hàm này cần trả về một `tuple` với tên món ăn là phần tử đầu tiên,
    theo sau là `set` nguyên liệu đã loại bỏ trùng lặp làm phần tử thứ hai.

    """

    return dish_name, set(dish_ingredients)


def check_drinks(drink_name, drink_ingredients):
    """Thêm "Cocktail" (có cồn) hoặc "Mocktail" (không cồn) vào sau `drink_name`, dựa trên `drink_ingredients`.

    Parameters:
        drink_name (str): Tên của đồ uống.
        drink_ingredients (list): Các nguyên liệu trong đồ uống.

    Returns:
        str: `drink_name` được nối thêm "Mocktail" hoặc "Cocktail".

    Hàm này cần trả về tên đồ uống theo sau bởi "Mocktail" (không cồn) hoặc
    tên đồ uống theo sau bởi "Cocktail" (có chứa cồn).

    """

    if not ALCOHOLS.isdisjoint(drink_ingredients):
        return drink_name + ' Cocktail'

    return drink_name + ' Mocktail'


def categorize_dish(dish_name, dish_ingredients):
    """Phân loại `dish_name` dựa trên `dish_ingredients`.

    Parameters:
        dish_name (str): Món ăn cần phân loại.
        dish_ingredients (set): Các nguyên liệu của món ăn.

    Returns:
        str: Tên món ăn được nối thêm ": <CATEGORY>".

    Hàm này cần trả về một chuỗi có dạng `dish name: <CATEGORY>` (nhóm món ăn mà món đó thuộc về).
    `<CATEGORY>` có thể là một trong các giá trị (VEGAN, VEGETARIAN, PALEO, KETO, hoặc OMNIVORE).
    Tất cả các món ăn đều sẽ "khớp" với một trong các nhóm được import từ `sets_categories_data.py`.

    """

    categories = ((VEGAN, 'VEGAN'),
                  (VEGETARIAN, 'VEGETARIAN'),
                  (KETO, 'KETO'),
                  (PALEO, 'PALEO'),
                  (OMNIVORE, 'OMNIVORE'))

    for category in categories:
        if set(dish_ingredients) <= category[0]:
            return dish_name + ': ' + category[1]
    return None


def tag_special_ingredients(dish):
    """So sánh các nguyên liệu của `dish` với `SPECIAL_INGREDIENTS`.

    Parameters:
        dish (tuple): (dish name, list of dish ingredients).

    Returns:
        tuple: Chứa (dish name, dish special ingredients).

    Trả về tên món ăn theo sau là `set` các nguyên liệu cần ghi chú đặc biệt trong mô tả món ăn.
    Trong phạm vi bài tập này, mọi chất gây dị ứng hoặc nguyên liệu đặc biệt cần theo dõi đều nằm trong
    hằng số SPECIAL_INGREDIENTS được import từ `sets_categories_data.py`.
    """

    return dish[0], (SPECIAL_INGREDIENTS & set(dish[1]))


def compile_ingredients(dishes):
    """Xác định các món `dishes` nào là `appetizers` và loại bỏ chúng.

    Parameters:
        dishes (list): Nhóm tên các món ăn.
        appetizers (list): Nhóm tên các món khai vị.

    Returns:
        list: Nhóm tên các món ăn không xuất hiện trong list món khai vị.

    Hàm này cần trả về list tên các món ăn sau khi đã loại bỏ tên các món khai vị.
    Cả hai list đều có thể chứa các phần tử trùng lặp và có thể cần loại bỏ trùng lặp.
    """

    combined_ingredients = set()

    for ingredients in dishes:
        combined_ingredients = combined_ingredients.union(ingredients)

    return combined_ingredients


def separate_appetizers(dishes, appetizers):
    """Xác định các món `dishes` nào là `appetizers` và loại bỏ chúng.

    Parameters:
        dishes (list): Nhóm tên các món ăn.
        appetizers (list): Nhóm tên các món khai vị.

    Returns:
        list: Nhóm tên các món ăn không xuất hiện trong list món khai vị.

    Hàm này cần trả về list tên các món ăn sau khi đã loại bỏ tên các món khai vị.
    Cả hai list đều có thể chứa các phần tử trùng lặp và có thể cần loại bỏ trùng lặp.
    """

    return list(set(dishes) - set(appetizers))


def singleton_ingredients(dishes, intersection):
    """Tìm các nguyên liệu đơn lẻ trong nhóm món ăn (các nguyên liệu chỉ xuất hiện một lần trên toàn bộ các món).

    Parameters:
        dishes (list): Nhóm các set nguyên liệu.
        intersection (set): Có thể là một trong các hằng số `<CATEGORY>_INTERSECTIONS` được import từ `sets_categories_data.py`.

    Returns:
        set: Chứa các nguyên liệu đơn lẻ.

    Mỗi món ăn được biểu diễn bằng một `set` các nguyên liệu của nó.

    Mỗi `<CATEGORY>_INTERSECTIONS` là phần giao (`intersection`) của tất cả các món ăn trong nhóm đó. `<CATEGORY>` có thể là một trong các giá trị:
        (VEGAN, VEGETARIAN, PALEO, KETO, hoặc OMNIVORE).

    Hàm này cần trả về một `set` gồm các nguyên liệu chỉ xuất hiện trong một món ăn duy nhất.
    """

    all_ingredients = set()

    for ingredients in dishes:
        all_ingredients = all_ingredients ^ ingredients

    return all_ingredients - intersection
