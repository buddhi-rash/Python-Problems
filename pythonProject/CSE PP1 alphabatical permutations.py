import itertools

n = int(input())
digits = list(map(int, input().split()))

permutations = list(itertools.permutations(digits))


def get_int(tup):
    integer = ""
    for digits in tup:
        integer += str(digits)
    return (integer)


first_digit = get_int(permutations[0])
nth_digit = get_int(permutations[n - 1])
last_digit = get_int(permutations[-1])

print(first_digit, nth_digit, last_digit)


