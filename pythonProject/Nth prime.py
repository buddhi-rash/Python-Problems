import math


def pri(n):
    if n % 2 == 0:
        return False

    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False

    return True


def prime(num):
    if num <= 10:
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        return primes[num - 1]

    n = 10
    lp = 29
    while n < num:
        lp += 2
        if pri(lp):
            n += 1

    return lp

