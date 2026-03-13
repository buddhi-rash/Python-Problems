grid = [[]]
for i in range(500):
    for j in range(500):
        if i == 0 and j == 0:
            grid[0].append(2)
        elif i == 0:
            upper = 1
            lower = grid[i][j - 1]
            paths = upper + lower
            grid[0].append(paths)
        elif j == 0:
            grid.append([])
            lower = 1
            upper = grid[i - 1][j]
            paths = upper + lower
            grid[i].append(paths)
        else:
            lower = grid[i][j - 1]
            upper = grid[i - 1][j]
            paths = upper + lower
            grid[i].append(paths)

t = int(input())
for _ in range(t):
    n, m = list(map(int, input().split()))
    mod = (10 ** 9 + 7)
    print(grid[n - 1][m - 1] % mod)