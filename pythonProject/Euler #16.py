t = int(input())
for _ in range(t):
    n = int(input())
    l = list(str(pow(2, n)))
    l = list(map(int, l))
    print(sum(l))
