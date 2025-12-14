import math

def to_base(num):
    if num < 0:
        return "under 0"
    digits = [num%4]
    while num > 1:
        num = num / 4
        digits.append(int(num % 4))
    digits.reverse()
    if digits[0] == 0:
        digits.pop(0)
    return digits

def from_base(digits):
    num = 0
    digits.reverse()
    for i in range(len(digits)):
        num += digits[i] * math.pow(4, i)
    return num