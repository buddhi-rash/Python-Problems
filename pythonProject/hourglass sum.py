import math
import os
import random
import re
import sys


def hourglass(mat):
    hour = -20
    for i in range(4):
        for j in range(4):
            hoursum = mat[i][j] + mat[i][j + 1] + mat[i][j + 2] + mat[i + 1][j + 1] + mat[i + 2][j] + mat[i + 2][
                j + 1] + mat[i + 2][j + 2]

            if hoursum > hour:
                hour = hoursum

    return hour


if __name__ == '__main__':

    arr = []

    for _ in range(6):
        arr.append(list(map(int, input().rstrip().split())))

    print(hourglass(arr))