def binary(num):
    binary_translated = ""
    while num > 0:
        binary_translated = str(num % 2) + binary_translated
        num //= 2
    return binary_translated

def expansion(binary):
    rev_bin = binary[::-1]
    exp = ""
    for i in range(len(rev_bin)):
        exp += f"{rev_bin[i]}*2^{i} + "
    return exp[:-2]

while True:
    number = int(input())
    if number < 1:
        break
    print(expansion(binary(number)))
