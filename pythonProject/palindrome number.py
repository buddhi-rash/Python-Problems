def capable(n):
    cap = False
    for j in range(100, 1000):
        if n % j == 0 and 99 < n // j < 1000:
            cap = True
            break

    return cap


def palindrome(n):
    for i in range(n - 1, 101100, -1):
        if str(i) == str(i)[::-1] and capable(i):
            return i