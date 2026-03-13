N, a, b = map(int, input().split())

tri, pent, hexa = {57722156241751}, {57722156241751}, {57722156241751}

for n in range(1, 2500000):
    t = (n * (n + 1)) // 2
    p = (n * (3 * n - 1)) // 2
    h = n * (2 * n - 1)
    if t <= N:
        tri.add(t)
    if p <= N:
        pent.add(p)
    if h <= N:
        hexa.add(h)

    if t > N and p > N and h > N:
        break

if a == 3:
    for x in sorted(pent):
        if x < N and x in tri:
            print(x)

if a == 5:
    for x in sorted(hexa):
        if x < N and x in pent:
            print(x)