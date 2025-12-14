import math

numbers_to_letters = {10:'A',11:'B',12:'C',13:'D',14:'E',15:'F'}
def to_base(old_num):
    if old_num < 0:
        return "under 0"
    n_num = old_num//16
    digits = []
    while old_num != 0:
        digits.append(old_num-(n_num*16))
        old_num = n_num
        n_num = old_num // 16

    digits.reverse()
    return with_letters(digits)

def with_letters(digits):
    for digit in digits:
        if digit < 10:
            continue
        else:
            digits[digits.index(digit)] = numbers_to_letters[digit]
    return digits

def without_letters(digits):
    for digit in digits:
        if type(digit) == int and digit < 10:
            continue
        else:
            digits[digits.index(digit)] = dict((letter, number) for number, letter in numbers_to_letters.items())[digit]
    return digits

def from_base(digits):
    num = 0
    digits = without_letters(digits)
    count = 0
    for digit in digits:
        num += digit * math.pow(16, count)
        count += 1
    return num