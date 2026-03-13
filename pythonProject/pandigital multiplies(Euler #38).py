n, k = map(int, input().split())

digits_list = [str(i) for i in range(1, k + 1)]


def ispandigit(num):
    n = ""
    i = 1
    while True:
        n += str(num * i)
        if len(n) >= k:
            break
        i += 1

    digl = list(n)
    digl.sort()
    if digits_list == digl:
        return True

    return False


for j in range(2, n + 1):
    if ispandigit(j):
        print(j)