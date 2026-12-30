from itertools import chain
from math import log10, floor, ceil


def largest(min_factor, max_factor):
    return get_extreme_palindrome_with_factors(max_factor, min_factor, 'largest')


def smallest(max_factor, min_factor):
    return get_extreme_palindrome_with_factors(max_factor, min_factor, 'smallest')


def get_extreme_palindrome_with_factors(max_factor, min_factor, extreme):
    palindromes_found = palindromes(max_factor, min_factor, reverse=(extreme == 'largest'))
    factor_pairs = None
    for palindrome in palindromes_found:
        factor_pairs = ((factor, palindrome // factor)
                        for factor in range(min_factor, max_factor + 1)
                        if palindrome % factor == 0)
        factor_pairs = list(pair for pair in factor_pairs
                            if min_factor <= pair[1] <= max_factor)
        if len(factor_pairs) > 0:
            break

    if not factor_pairs:
        return (None, [])

    return (palindrome, factor_pairs)


def reverse_num(number):
    reversed_nums = 0
    while number > 0:
        reversed_nums *= 10
        reversed_nums += (number % 10)
        number //= 10
    return reversed_nums


def num_digits(number):
    return int(floor(log10(number) + 1))


def palindromes(max_factor, min_factor, reverse=False):
    """Tạo ra tất cả các số palindrome giữa `min_factor`**2 và `max_factor`**2.
    Nếu `reverse` là True, các số palindrome sẽ được tạo theo thứ tự giảm dần,
    từ `max_factor`**2 về `min_factor`**2. Điều này cần thiết cho
    `largest_palindrome`, vì hàm sẽ không phải duyệt qua
    phần lớn các số palindrome chỉ để tìm số cần tìm.
    """
    if max_factor < min_factor:
        raise ValueError('min must be <= max')

    minimum = min_factor ** 2
    maximum = max_factor ** 2

    def gen_palindromes_of_length(digit_count, reverse=reverse):
        """Tạo ra tất cả các số palindrome có `nd` chữ số và nằm
        trong khoảng mong muốn.
        Tương tự, nếu `reverse` là True, các số palindrome được tạo theo
        thứ tự đảo ngược.
        """
        even_nd = (digit_count % 2 == 0)

        min_left_half = max(10 ** (int(ceil(digit_count / 2)) - 1),
                            minimum // (10 ** (digit_count // 2)))
        max_left_half = min((10 ** int(ceil(digit_count / 2))) - 1,
                            maximum // (10 ** (digit_count // 2)))

        current_left_half = min_left_half if not reverse else max_left_half

        def make_palindrome(left_half, even_nd=False):
            right_half = (reverse_num(left_half)
                          if even_nd
                          else reverse_num(left_half // 10))
            return (left_half * (10 ** (digit_count // 2))) + right_half

        if not reverse:
            while current_left_half <= max_left_half:
                palindrome = make_palindrome(current_left_half, even_nd)
                if minimum <= palindrome <= maximum:
                    yield palindrome
                elif palindrome > maximum:
                    # since palindromes are generated in increasing order,
                    #   we break out of the loop once we've exceeded the
                    #   maximum value
                    break
                current_left_half += 1
        else:
            while current_left_half >= min_left_half:
                palindrome = make_palindrome(current_left_half, even_nd)
                if minimum <= palindrome <= maximum:
                    yield palindrome
                elif palindrome < minimum:
                    # since palindromes are generated in decreasing order,
                    #   we break out of the loop once we've gone below the
                    #   minimum value
                    break
                current_left_half -= 1

    min_nd = num_digits(minimum)
    max_nd = num_digits(maximum)

    lengths = (range(min_nd, max_nd + 1)
               if not reverse
               else range(max_nd, min_nd - 1, -1))

    return chain(*map(gen_palindromes_of_length, lengths))
