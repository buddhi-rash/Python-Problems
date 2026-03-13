n, k = map(int, input().split())


def iscompatible(n, k):
    dl = list(str(n))
    dl.sort()
    for i in range(2, k + 1):
        l = list(str(i * n))
        l.sort()
        if dl != l:
            return False

    return True


for i in range(125874, n + 1):
    if iscompatible(i, k):
        temp = [i * j for j in range(1, k + 1)]
        print(*temp)
