def abundant(n):
    divisors = [1]
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            if i ** 2 == n:
                divisors.append(i)
            else:
                divisors.append(i)
                divisors.append(n // i)

    if n < sum(divisors):
        return True
    return False


abd = []
for i in range(12, 28112):
    if abundant(i):
        abd.append(i)


def can_abd(n):
    for ele in abd:
        if ele > n:
            return ("NO")
        if (n - ele) in abd:
            return ("YES")
    return ("No")


t = int(input())
for _ in range(t):
    n = int(input())
    if n > 28123:
        print("YES")
    else:
        print(can_abd(n))