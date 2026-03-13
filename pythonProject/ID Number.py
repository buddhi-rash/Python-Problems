#!/bin/python3

import math
import os
import random
import re
import sys


#
# Complete the 'evaluatorFileHandling' function below.
#
# The function accepts following parameters:
#  1. STRING input_file
#  2. STRING output_file
#

def evaluatorFileHandling(input_file, output_file):


# DO NOT CHANGE ANYTHING ABOVE THIS LINE

# #################################

# Use input_file and output_file as the file paths

# Write your code here
    file = open(input_file)

    def sep(details) :
        list_1 = details.split()
        return list_1

    def calc(mo, day):
        mo, day = int(mo), int(day)
        if mo > 2:
            dates = day+31*(mo-1)-2-round(mo/3)
        elif mo == 1:
            dates = day
        else:
            dates = day+31
        return dates

    def sec_index(bday):
        list_2 = bday.split("-")
        b_year, b_mo, b_day = list_2[0], list_2[1], list_2[2]
        dates = calc(b_mo, b_day)
        if int(b_year) % 4 == 0 and int(b_mo) > 2:
            dates += 1
        return [b_year, dates]

    prev_ord_year = None
    last_digit = 1

    for line in file:
        list_1 = sep(line)
        index = sec_index((list_1[1]))
        name = list_1[0]
        id_sec_num = index[1]

        if prev_ord_year == int(index[0]):
            last_digit = last_digit+1
        else:
            last_digit = 1
        if list_1[2] == "F":
            id_sec_num = int(index[1])+500

        prev_ord_year = int(index[0])
        ld = f"{last_digit:03d}"
        sd = f"{id_sec_num:03d}"

        file_out = open(output_file, "a")
        file_out.write(f"{name}{" "}{index[0]}{sd}{ld}")

evaluatorFileHandling("E:/New folder/case2.txt","C:/Users/CHAMA COMPUTERS/Desktop/New folder (2)/case21.txt")