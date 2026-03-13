def maxsum(triangle, i, j):
    c = triangle[i][j]
    if i == n - 1:
        return c
    else:
        return max(c + maxsum(triangle, i + 1, j), c + maxsum(triangle, i + 1, j + 1))


t = int(input())
for _ in range(t):
    n = int(input())
    triangle = []
    for k in range(n):
        triangle.append(list(map(int, input().split())))

    print(maxsum(triangle, 0, 0))
