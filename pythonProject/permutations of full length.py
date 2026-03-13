def permutations(digits, carrier):
    if len(digits) == 0:
        print("".join(carrier))

    for i in range(len(digits)):
        permutations(digits[:i]+digits[i+1:], carrier+[digits[i]])

digits = list(input().split())
carrier = []
permutations(digits,carrier)
