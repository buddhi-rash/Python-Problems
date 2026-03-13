def divisors(n):
    dc = 1
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    for p in primes:
        if p * p > n:
            break
        a = 0
        while n % p == 0:
            n //= p
            a += 1
        dc *= (a + 1)
    if n > 1:
        dc *= 2

    return dc


def triangular(n):
    dc = 0
    i = 2
    while dc < n + 1:
        trang = i * (i + 1) // 2
        i += 1
        dc = divisors(trang)

    return trang


t = int(input())
for _ in range(t):
    n = int(input())
    print(triangular(n))