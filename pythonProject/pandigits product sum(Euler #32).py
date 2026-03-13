n = int(input())
digits = [str(i) for i in range(1, n + 1)]
digits.sort()


def pandigit(a, b, c):
    if len(str(a)) + len(str(b)) + len(str(c)) == n:
        pd = []
        da, db, dc = list(str(a)), list(str(b)), list(str(c))
        pd.extend(da)
        pd.extend(db)
        pd.extend(dc)

        pd.sort()

        if pd == digits:
            return True
    return False


pandigits = []
for i in range(1, 10 ** (n // 2) + 1):
    for j in range(10 ** (n // 2) // i):
        pro = i * j
        if pandigit(i, j, pro) and pro not in pandigits:
            pandigits.append(pro)

print(sum(pandigits))