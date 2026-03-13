def sumdiv(n):
    s = 1
    for i in range(2, int(n ** 0.5) + 1):

        if n % i == 0:
            if i ** 2 == n:
                s += i
            else:
                s += (i + n // i)

    return s


s = [220, 284]

k = 285

while k < 10 ** 5:
    a = sumdiv(k)
    b = sumdiv(a)

    if a == b:
        pass

    elif b == k and a not in s and b not in s:
        s.append(b)
        s.append(a)

    k += 1

s.sort()

t = int(input())
for _ in range(t):
    N = int(input())
    sums = 0
    for ele in s:
        if ele >= N:
            break
        else:
            sums += ele

    print(sums)