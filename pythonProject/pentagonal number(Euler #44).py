pentagonal = [0]


def pentagon(n):
    return (n * (3 * n - 1)) // 2


def ispentagon(n):
    if (1 + (1 + 24 * n) ** 0.5) % 6 == 0:
        return True
    return False


N, k = map(int, input().split())

n = k + 1

while n < N:
    pn = pentagon(n)
    pnk = pentagon(n - k)
    n += 1
    if ispentagon(pn - pnk) or ispentagon(pn + pnk):
        print(pn)