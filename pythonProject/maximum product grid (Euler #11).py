def product(mat):
    maximum = 0
    # vertical and horizontal
    for i in range(20):
        for j in range(17):
            hor, ver = 1, 1
            for k in range(4):
                hor *= mat[i][j + k]
                ver *= mat[j + k][i]
                maximum = max(maximum, hor, ver)

    # diagonal
    for i in range(17):
        for j in range(17):
            dia_h1, dia_v1, dia_h2, dia_v2 = 1, 1, 1, 1
            for k in range(4):
                dia_h1 *= mat[i + k][j + k]
                dia_v1 *= mat[j + k][i + k]
                dia_h2 *= mat[i + k][19 - j - k]
                dia_v2 *= mat[j + k][19 - i - k]
                maximum = max(maximum, dia_h1, dia_v1, dia_h2, dia_v2)

    return maximum


grid = []
for grid_i in range(20):
    grid_t = [int(grid_temp) for grid_temp in input().strip().split(' ')]
    grid.append(grid_t)
print(product(grid))