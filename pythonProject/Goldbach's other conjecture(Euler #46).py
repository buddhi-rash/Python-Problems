def isprime(n):
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


t = int(input())
for _ in range(t):
    count = 0
    n = int(input())
    for i in range(1, int(((n - 3) / 2) ** 0.5) + 1):
        y = n - 2 * i * i
        if isprime(y):
            count += 1

    print(count)