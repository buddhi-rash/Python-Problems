def repeative(n):
    seen_remainders = {}
    value = 1
    position = 0

    while value != 0:
        if value in seen_remainders:
            return position - seen_remainders[value]

        seen_remainders[value] = position
        value *= 10
        value %= n
        position += 1

    return 0


rep = {}
for i in range(1, 10001):
    r = repeative(i)
    rep[i] = r

t = int(input())
for _ in range(t):
    n = int(input())
    maxi = 0
    out = 0
    for i in range(1, n):
        if maxi < rep[i]:
            maxi = rep[i]
            out = i
    print(out)

