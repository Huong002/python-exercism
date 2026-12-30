"""Các hàm để tạo, biến đổi và thêm tiền tố vào chuỗi."""


def add_prefix_un(word):
    """Lấy từ đã cho và thêm tiền tố 'un'.

    Parameters:
        word (str): Từ gốc.

    Returns:
        str: Từ gốc đã được gắn tiền tố 'un' ở đầu.
    """

    return 'un' + word


def make_word_groups(vocab_words):
    """Biến đổi một list chứa tiền tố và các từ vựng.

    Parameters:
        vocab_words (list[str]): Các từ vựng với tiền tố nằm ở chỉ số đầu tiên.

    Returns:
        str: Tiền tố theo sau bởi các từ vựng đã được gắn tiền tố.

    Hàm này nhận vào một list chuỗi `vocab_words` và trả về một chuỗi
    gồm tiền tố và các từ đã gắn tiền tố, phân tách bởi ' :: '.

    Examples:
        >>> list('en', 'close', 'joy', 'lighten')
        'en :: enclose :: enjoy :: enlighten'.

    """

    prefix = vocab_words[0]
    joiner = ' :: ' + prefix

    return joiner.join(vocab_words)


def remove_suffix_ness(word):
    """Bỏ hậu tố khỏi từ đồng thời lưu ý quy tắc chính tả.

    Parameters:
        word (str): Từ cần bỏ hậu tố.

    Returns:
        str: Từ đã bỏ hậu tố và điều chỉnh chính tả.

    Examples:
        >>> remove_suffix_ness('heaviness')
        'heavy'

        >>> remove_suffix_ness('sadness')
        'sad'

    """

    word = word[:-4]
    if word[-1] == 'i':
        word = word[:-1] + 'y'

    return word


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

    word = sentence.split()[index]

    if word[-1] == '.':
        word = word[:-1] + 'en'
    else:
        word = word + 'en'

    return word
