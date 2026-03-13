import math

def encryption(s):
    # Write your code here
    # removing the spaces
    L = len(s)
    l = math.sqrt(len(s))
    row = math.floor(l)
    column = math.ceil(l)
    if row * column < L:
        row += 1
    grid = []
    for i in range(0, L, column):
        grid.append(s[i: i + column])

    encrypted_list = []

    for j in range(column):
        en_str = ""
        for k in range(row):
            if j < len(grid[k]):
                en_str += grid[k][j]
        encrypted_list.append(en_str)

    return " ".join(encrypted_list)