import math




def prime(n):
    prime = True
    for j in range(2, int(math.sqrt(n)) + 1):
        if n % j == 0:
            prime = False
            break

    return prime


def large(n):
    if prime(n):
        largest = n
    else:
        for i in range(2, n // 2 + 1):
            if n % i == 0:
                if prime(n // i):
                    largest = n // i
                    break

    return largest
