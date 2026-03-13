from itertools import permutations

n = int(input())

l = list(permutations(range(n + 1)))

pandigits = []

primes = [2, 3, 5, 7, 11, 13, 17]
for tupes in l:
    compatible = True
    for i in range(n - 2):
        digit = tupes[i + 1] * 100 + tupes[i + 2] * 10 + tupes[i + 3]
        if digit % primes[i] != 0:
            compatible = False
            break
    if compatible:
        num = ""
        for d in tupes:
            num += str(d)

        pandigits.append(int(num))

print(sum(pandigits))