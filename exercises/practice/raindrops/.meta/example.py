def convert(number):
    """
    Chuyển đổi một số thành chuỗi tương ứng với âm thanh giọt mưa.
    """

    result = ''
    if number % 3 == 0:
        result += 'Pling'
    if number % 5 == 0:
        result += 'Plang'
    if number % 7 == 0:
        result += 'Plong'

    if not result:
        result = str(number)
    return result