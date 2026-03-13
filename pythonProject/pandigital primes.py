from itertools import permutations

pandigits = []
for i in range(1, 10):
    l = list(permutations(range(1, i + 1)))
    pandigits.extend(l)


def isprime(n):
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


digits = []
for tupes in pandigits:
    digit = int(''.join(map(str, tupes)))
    if isprime(digit):
        digits.append(digit)
digits = digits[1:]
digits.sort()

t = int(input())
for _ in range(t):
    n = int(input())
    out = -1
    for digit in digits:
        if digit > n:
            break
        if digit > out:
            out = digit

    print(out)