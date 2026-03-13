def coll(n, collmap):
    if n in collmap:
        return collmap[n]
    elif n == 1:
        collmap[n] = 1
    elif n % 2 == 0:
        collmap[n] = 1 + coll(n // 2, collmap)
    else:
        collmap[n] = 1 + coll(3 * n + 1, collmap)

    return collmap[n]


collmap = {}
j, l = 1, 0
n = int(input())
print(coll(n,collmap))

def collatz(start, end, l, collmap):
    for i in range(start, end + 1):
        length = coll(i, collmap)
        if length > l:
            l = length
            j = i
        elif length == l:
            j = max(j, i)
    return j

def collatz(start,end,l):
    for i in range(start,end+1):
        coll(i,collmap)
        if collmap[i] > l:
            l = collmap[i]
            j = i
        elif collmap[i] == l:
            j = max(j,i)
    return j