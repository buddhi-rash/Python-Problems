primes = [True] * (10 ** 7 + 1)
primes[0], primes[1] = False, False
for i in range(2, int(10 ** 3.5) + 1):
    if primes[i]:
        for j in range(i ** 2, 10 ** 7 + 1, i):
            primes[j] = False

N = int(input())

maxi = 0
a_1, b_1 = 0, 0
for a in range(-N, N + 1):
    for b in range(-N, N + 1):
        n = 0
        while True:
            num = n ** 2 + a * n + b
            n += 1
            if not primes[num]:
                break

        if n > maxi:
            maxi = n
            a_1, b_1 = a, b

print(a_1, b_1)

