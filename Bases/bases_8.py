import math

def to_base(num):
    if num < 0:
        return "under 0"
    digits = [num%8]
    while num > 1:
        num = num / 8
        digits.append(int(num % 8))
    digits.reverse()
    if digits[0] == 0:
        digits.pop(0)
    return digits

def from_base(digits):
    num = 0
    digits.reverse()
    for i in range(len(digits)):
        num += digits[i] * math.pow(8, i)
    return num