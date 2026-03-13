div = 10 ** 9 + 7


def s(n):
    if n == 1:
        return 1
    i = n // 2
    s = (3 + 2 * i * (8 * i ** 2 + 15 * i + 13)) // 3
    return s % div


t = int(input())
for _ in range(t):
    n = int(input())
    print(s(n))
