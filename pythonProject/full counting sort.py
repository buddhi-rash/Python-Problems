#!/bin/python3

import math
import os
import random
import re
import sys


#
# Complete the 'countSort' function below.
#
# The function accepts 2D_STRING_ARRAY arr as parameter.
#

def countSort(arr):
    # Write your code here
    for i in range(n // 2):
        arr[i][1] = "-"

    integer_list = list(set([arr[i][0] for i in range(n)]))
    integer_list.sort()

    hashi = {}

    for subset in arr:
        integer = subset[0]
        if integer in hashi:
            hashi[integer].append(subset[1])
        else:
            hashi[integer] = [subset[1]]

    statement = ""
    for num in integer_list:
        statement += " ".join(hashi[num]) + " "

    print(statement)


if __name__ == '__main__':
    n = int(input().strip())

    arr = []

    for _ in range(n):
        arr.append(input().rstrip().split())

    countSort(arr)
