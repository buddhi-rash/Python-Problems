#!/bin/python3

import math
import os
import random
import re
import sys


#
# Complete the 'bomberMan' function below.
#
# The function is expected to return a STRING_ARRAY.
# The function accepts following parameters:
#  1. INTEGER n
#  2. STRING_ARRAY grid
#

def bomberMan(n, grid):
    # Write your code here
    def twosecs(grid):
        ng = [['O' for i in range(c)] for j in range(r)]
        for i in range(r):
            for j in range(c):
                if grid[i][j] == 'O':
                    ng[i][j] = '.'
                    if i < r - 1:
                        ng[i + 1][j] = '.'
                    if i > 0:
                        ng[i - 1][j] = '.'
                    if j < c - 1:
                        ng[i][j + 1] = '.'
                    if j > 0:
                        ng[i][j - 1] = '.'
        return ng

    if n == 1:
        return grid

    if n % 2 == 0:
        return ['O' * c for _ in range(r)]

    grid_after_first_explosion = twosecs(grid)
    grid_after_second_explosion = twosecs(grid_after_first_explosion)

    if (n // 2) % 2 == 1:
        final_grid = grid_after_first_explosion
    else:
        final_grid = grid_after_second_explosion

    out = [''.join(row) for row in final_grid]
    return out


if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    r = int(first_multiple_input[0])

    c = int(first_multiple_input[1])

    n = int(first_multiple_input[2])

    grid = []

    for _ in range(r):
        grid_item = input()
        grid.append(grid_item)

    result = bomberMan(n, grid)

    print(result)
