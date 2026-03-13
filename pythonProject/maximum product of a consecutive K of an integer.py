def mul(arr):
    prod = 1
    for dig in arr:
        prod *= dig

    return prod


def product(num, n, k):
    numm = list(num)
    num = list(map(int, numm))
    maximum = 0
    for i in range(n - k):
        arr = num[i:i + k]
        maximum = max(maximum, mul(arr))

    return maximum  