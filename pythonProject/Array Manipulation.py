def arrayManipulation(n, queries):
    # Write your code here
    arr = [0] * n
    for q in queries:
        a, b, k = map(int, q.split())
        arr[a - 1] += k
        if b < n:
            arr[b] -= k

    maxi = 0
    value = 0
    for v in arr:
        value += v
        if value > maxi:
            maxi = value

    return maxi