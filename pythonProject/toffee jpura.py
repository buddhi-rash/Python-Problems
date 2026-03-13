def gcd(x, y):
    while x != y:
        if x > y:
            x -= y
        else:
            y -= x
    return x


testcases = int(input())

for _ in range(testcases):
    [t, c, ch] = map(int, input().split())
    x = gcd(t, c)
    y = gcd(x, ch)
    print(y)
