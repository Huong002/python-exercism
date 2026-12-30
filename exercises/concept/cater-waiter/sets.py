"""Các hàm tổng hợp món ăn và nguyên liệu cho một công ty cung cấp dịch vụ ăn uống."""

from sets_categories_data import (
    VEGAN,
    VEGETARIAN,
    KETO,
    PALEO,
    OMNIVORE,
    ALCOHOLS,
    SPECIAL_INGREDIENTS,
)


def clean_ingredients(dish_name, dish_ingredients):
    """Loại bỏ các phần tử trùng lặp khỏi `dish_ingredients`.

    Parameters:
        dish_name (str): Tên của món ăn.
        dish_ingredients (list): Các nguyên liệu của món ăn.

    Returns:
        tuple: Chứa (dish name, ingredient set).

    Hàm này nên trả về một `tuple` với tên món ăn là phần tử đầu tiên,
    theo sau là `set` các nguyên liệu đã loại bỏ trùng lặp làm phần tử thứ hai.

    """

    pass


def check_drinks(drink_name, drink_ingredients):
    """Nối thêm "Cocktail" (có cồn) hoặc "Mocktail" (không cồn) vào `drink_name`, dựa trên `drink_ingredients`.

    Parameters:
        drink_name (str): Tên của đồ uống.
        drink_ingredients (list): Các nguyên liệu trong đồ uống.

    Returns:
        str: `drink_name` được nối thêm "Mocktail" hoặc "Cocktail".

    Hàm này nên trả về tên đồ uống theo sau là "Mocktail" (không cồn) và tên đồ
    uống theo sau là "Cocktail" (có cồn).

    """

    pass


def categorize_dish(dish_name, dish_ingredients):
    """Phân loại `dish_name` dựa trên `dish_ingredients`.

    Parameters:
        dish_name (str): Món ăn cần phân loại.
        dish_ingredients (set): Các nguyên liệu của món ăn.

    Returns:
        str: Tên món ăn được nối thêm ": <CATEGORY>".

    Hàm này nên trả về một chuỗi có dạng `dish name: <CATEGORY>` (cho biết món ăn thuộc nhóm bữa ăn nào).
    `<CATEGORY>` có thể là bất kỳ giá trị nào trong (VEGAN, VEGETARIAN, PALEO, KETO, hoặc OMNIVORE).
    Tất cả các món ăn đều sẽ "phù hợp" với một trong các nhóm được import từ `sets_categories_data.py`
    """

    pass


def tag_special_ingredients(dish):
    """So sánh nguyên liệu của `dish` với `SPECIAL_INGREDIENTS`.

    Parameters:
        dish (tuple): (tên món ăn, list các nguyên liệu của món ăn).

    Returns:
        tuple: Chứa (dish name, dish special ingredients).

    Trả về tên món ăn theo sau là `set` các nguyên liệu cần ghi chú đặc biệt trong phần mô tả món ăn.
    Trong phạm vi bài tập này, mọi chất gây dị ứng hoặc nguyên liệu đặc biệt cần theo dõi đều nằm trong
    hằng số SPECIAL_INGREDIENTS được import từ `sets_categories_data.py`.
    """

    pass


def compile_ingredients(dishes):
    """Tạo một list nguyên liệu tổng hợp.

    Parameters:
        dishes (list): Các set nguyên liệu của từng món ăn.

    Returns:
        set: Các nguyên liệu được tổng hợp từ `dishes`.

    Hàm này nên trả về một `set` chứa tất cả nguyên liệu từ mọi món ăn được liệt kê.
    """

    pass


def separate_appetizers(dishes, appetizers):
    """Xác định món nào trong `dishes` là `appetizers` và loại bỏ chúng.

    Parameters:
        dishes (list): Nhóm tên các món ăn.
        appetizers (list): Nhóm tên các món khai vị.

    Returns:
        list: Nhóm tên các món ăn không xuất hiện trong danh sách món khai vị.

    Hàm này nên trả về list tên các món ăn sau khi đã loại bỏ tên các món khai vị.
    Cả hai list đều có thể chứa phần tử trùng lặp và có thể cần loại bỏ trùng lặp.
    """

    pass


def singleton_ingredients(dishes, intersection):
    """Tìm các nguyên liệu đơn lẻ trong nhóm món ăn (nguyên liệu chỉ xuất hiện một lần trên toàn bộ các món).

    Parameters:
        dishes (list): Nhóm các set nguyên liệu.
        intersection (set): Có thể là một trong các hằng số `<CATEGORY>_INTERSECTIONS` được import từ `sets_categories_data.py`.

    Returns:
        set: Chứa các nguyên liệu đơn lẻ.

    Mỗi món ăn được biểu diễn bằng một `set` các nguyên liệu của nó.

    Mỗi `<CATEGORY>_INTERSECTIONS` là một phép `intersection` (giao) của tất cả các món trong nhóm đó. `<CATEGORY>` có thể là bất kỳ giá trị nào trong:
        (VEGAN, VEGETARIAN, PALEO, KETO, hoặc OMNIVORE).

    Hàm này nên trả về một `set` các nguyên liệu chỉ xuất hiện trong một món ăn duy nhất.
    """

    pass
