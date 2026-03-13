import math

string = input()
n = len(string)

Permutations = math.factorial(n)

string_ele = set(string)

for ele in string_ele:
    Permutations //= math.factorial(string.count(ele))

print(int(Permutations))