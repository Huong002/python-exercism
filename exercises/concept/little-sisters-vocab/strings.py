"""Các hàm để tạo, biến đổi và thêm tiền tố cho chuỗi."""


def add_prefix_un(word):
    """Lấy từ đã cho và thêm tiền tố 'un'.

    Parameters:
        word (str): Từ gốc.

    Returns:
        str: Từ gốc được thêm tiền tố 'un' ở đầu.
    """

    pass


def make_word_groups(vocab_words):
    """Biến đổi một list chứa tiền tố và các từ.

    Parameters:
        vocab_words (list[str]): Các từ vựng với tiền tố ở chỉ số đầu tiên.

    Returns:
        str: Tiền tố theo sau là các từ vựng đã được áp dụng tiền tố.

    Hàm này nhận một list chuỗi `vocab_words` và trả về một chuỗi
    gồm tiền tố và các từ đã áp dụng tiền tố, phân tách bởi ' :: '.

    Examples:
        >>> list('en', 'close', 'joy', 'lighten')
        'en :: enclose :: enjoy :: enlighten'.

    """

    pass


def remove_suffix_ness(word):
    """Xoá hậu tố khỏi từ đồng thời lưu ý quy tắc chính tả.

    Parameters:
        word (str): Từ cần xoá hậu tố.

    Returns:
        str: Từ đã xoá hậu tố & được điều chỉnh chính tả.

    Examples:
        >>> remove_suffix_ness('heaviness')
        'heavy'

        >>> remove_suffix_ness('sadness')
        'sad'

    """

    pass


def adjective_to_verb(sentence, index):
    """Chuyển tính từ trong câu thành động từ.

    Parameters:
        sentence (str): Câu chứa từ được dùng như tính từ.
        index (int): Chỉ số của tính từ cần trích xuất và biến đổi.

    Returns:
        str: Tính từ đã trích xuất ở dạng động từ.

    Examples:
        >>> adjective_to_verb('It got dark as the sun set.', 2)
        'darken'

        >>> adjective_to_verb('The ink stains her fingers black.', -1)
        'blacken'

    """

    pass
