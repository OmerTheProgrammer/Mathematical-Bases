import math

numbers_to_letters = {0:'A',1:'B',2:'C',3:'D',4:'E',5:'F',6:'G',7:'H',8:'I',9:'J',10:'K',11:'L',12:'M',13:'N',14:'O',15:'P',16:'Q',17:'R',18:'S',19:'T',20:'U',21:'V',22:'0',23:'1',24:'2',25:'3',26:'4',27:'5',28:'6',29:'7',30:'8',31:'9'}
def to_base(old_num):
    if old_num == 0:
        return with_letters([0])
    if old_num < 0:
        return "under 0"
    n_num = old_num//32
    digits = []
    while old_num != 0:
        digits.append(old_num-(n_num*32))
        old_num = n_num
        n_num = old_num // 32
    return with_letters(digits)

def with_letters(digits):
    for digit in digits:
        digits[digits.index(digit)] = numbers_to_letters[digit]
    return digits

def without_letters(digits):
    for digit in digits:
        digits[digits.index(digit)] = dict((letter, number) for number, letter in numbers_to_letters.items())[digit]
    return digits

def from_base(digits):
    num = 0
    digits = without_letters(digits)
    count = 0
    for digit in digits:
        num += digit * math.pow(32, count)
        count += 1
    return num