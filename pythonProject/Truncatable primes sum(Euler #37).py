n = int(input())
primes = [True] * (n + 1)

primes[0], primes[1] = False, False

for i in range(2, int(n ** 0.5) + 1):
    if primes[i]:
        for j in range(i ** 2, n + 1, i):
            primes[j] = False


def istruncatable(num):
    # right to left
    n = str(num)
    while int(n) > 10:
        n = n[:-1]
        if not primes[int(n)]:
            return False
    # left to right
    n = str(num)
    while int(n) > 10:
        n = n[1:]
        if not primes[int(n)]:
            return False

    return True


s = 0
for k in range(10, n):
    if primes[k] and istruncatable(k):
        s += k

print(s)