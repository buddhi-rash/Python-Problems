'''Power of n using recursion'''


def power(x,n):
    if n == 1:
        return x
    if n % 2 == 0:
        return power(x, n//2)**2
    else:
        return x * power(x, n//2)**2

