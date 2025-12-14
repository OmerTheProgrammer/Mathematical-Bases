def to_base(num):
    if num < 0:
        return "under 0"
    digits = [num%2]
    while num > 1:
        num = num / 2
        digits.append(int(num % 2))
    digits.reverse()
    if digits[0] == 0:
        digits.pop(0)
    return digits

def split_4_with_spaces(digits):
    binar_num = ""
    for i in range(len(digits)):
        if i%4 == 0:
            binar_num += " "
        binar_num += str(digits[i])
    return binar_num

def from_base(digits):
    decimal_num = 0
    for i, bit in enumerate(digits[::-1]):
        if bit == 1:
            decimal_num += 2 ** i
    return decimal_num
