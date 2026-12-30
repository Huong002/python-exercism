import math

def divisor_generator(number):
    """Trả về một list không có thứ tự chứa các ước số của n (1 < number).

    :param number: int một số nguyên dương
    :return: list các ước số kiểu int
    """

    for index in range(2, int(math.sqrt(number)) + 1):
        if number % index == 0:
            yield index
            if index * index != number:
                yield number // index


def classify(number):
    """Một số hoàn hảo bằng tổng các ước số dương của nó.

    :param number: int một số nguyên dương
    :return: str phân loại của số nguyên đầu vào
    """

    if number <= 0:
        raise ValueError('Classification is only possible for positive integers.')

    aliquot_sum = sum(divisor_generator(number)) + (1 if number > 1 else 0)

    if aliquot_sum < number:
        return 'deficient'
    elif aliquot_sum == number:
        return 'perfect'
    else:
        return 'abundant'