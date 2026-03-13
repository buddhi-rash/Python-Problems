import math

n, k = map(int, input().split())

sums = 0


def maximumcomb(n):
    s = 0

    if n % 2 == 0:
        midpoint = n // 2
        if math.comb(n, midpoint) > k:
            s += 1
        i = midpoint - 1
        while math.comb(n, i) > k:
            s += 2
            i -= 1

    else:
        midpoint = (n - 1) // 2
        i = midpoint
        while math.comb(n, i) > k:
            s += 2
            i -= 1

    return s


for i in range(1, n + 1):
    if maximumcomb(i) > 0:
        sums += maximumcomb(i)

print(sums)
