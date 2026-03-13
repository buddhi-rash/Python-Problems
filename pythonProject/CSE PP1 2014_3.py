def number_of_ways(num):
    one_up = 1
    two_up = 0
    for i in range(num):
        ways = one_up + two_up
        two_up = one_up
        one_up = ways

    return one_up
try:
    stair = int(input())
    print(number_of_ways(stair))
except Exception:
    print("Error")