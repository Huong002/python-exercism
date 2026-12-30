"""Các hàm hỗ trợ chỉnh sửa bài tập làm văn bằng cách thao tác chuỗi."""


def capitalize_title(title):
    """Chuyển chữ cái đầu tiên của mỗi từ trong tiêu đề thành chữ in hoa nếu cần.

    Parameters:
        title (str): Tiêu đề bài văn cần chuyển sang kiểu viết hoa đầu mỗi từ (title case).

    Returns:
        str: Chuỗi tiêu đề ở dạng title case (các chữ cái đầu được viết hoa).
    """

    return title.title()


def check_sentence_ending(sentence):
    """Kiểm tra phần cuối câu để xác nhận có dấu chấm hay không.

    Parameters:
        sentence (str): Một câu cần kiểm tra.

    Returns:
        bool: Câu có được đặt dấu chấm câu đúng cách hay không?
    """

    return sentence.endswith(".")


def clean_up_spacing(sentence):
    """Xoá mọi khoảng trắng ở đầu hoặc cuối câu.

    Parameters:
        sentence (str): Một câu cần xoá các ký tự khoảng trắng ở đầu và cuối.

    Returns:
        str: Một câu đã được xoá sạch các ký tự khoảng trắng ở đầu và cuối.
    """

    clean_sentence = sentence.strip()
    return clean_sentence


def replace_word_choice(sentence, old_word, new_word):
    """Thay thế một từ trong câu đã cho bằng một từ mới.

    Parameters:
        sentence (str): Một câu cần thay thế từ.
        old_word (str): Từ cần thay thế.
        new_word (str): Từ thay thế.

    Returns:
        str: Câu đầu vào với các từ mới thay cho các từ cũ.
    """

    better_sentence = sentence.replace(old_word, new_word)
    return better_sentence
