def turn_0_to_1(str_1,i):
    str_1[i] = 1
    str_1.pop(i+1)

    return str_1

def check(str_1,str_2):
    upper_pointer = 0
    below_pointer = 0

    while below_pointer < len(str_2) and upper_pointer < len(str_1):
        if str_1[upper_pointer] == str_2[below_pointer]:
            pass

        elif upper_pointer < len(str_1)-1 and str_1[upper_pointer] == 0 and str_1[upper_pointer+1] == 0:
            turn_0_to_1(str_1, upper_pointer)

        else:
            return "No"


        upper_pointer += 1
        below_pointer += 1

    return "Yes"

str_1,str_2 = input().split()
str_1 = list(map(int,str_1))
str_2 = list(map(int,str_2))
print(check(str_1,str_2))
