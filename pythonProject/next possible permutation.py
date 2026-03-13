import itertools
from itertools import permutations
n = input()
permutation = (itertools.permutations(n))

perm_list = []
for perm in permutation:
    perm_list.append("".join(perm))
perm_list = list(map(int, perm_list))
perm_set = set(perm_list)
perm_list = list(perm_set)
perm_list.sort()

ind = perm_list.index(int(n))

try:
    print(perm_list[ind+1])
except IndexError:
    print("Not Possible")
