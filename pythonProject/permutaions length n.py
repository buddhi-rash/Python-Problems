def permutations(digits, carrier,n,perm_list):
    if len(carrier) == n:
        perm_list.append("".join(carrier))

    for i in range(len(digits)):
        permutations(digits[:i]+digits[i+1:], carrier+[digits[i]],n,perm_list)

digits = list(input().split())
n = int(input())
carrier,perm_list = [],[]
permutations(digits,carrier,n,perm_list)
perm_list.sort() ; print(perm_list)