'''sum of a list using recursion'''


def summ(l):
    if len(l) == 1:
        return l[0]
    return l[0] + summ(l[1:])
