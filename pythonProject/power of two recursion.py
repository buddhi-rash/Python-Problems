
n = int(input())

def poweroftwo(i):
    if n == i:
        return True
    if n > i:
        return poweroftwo(2 * i)
    else:
        return False


def co_factor_matrix(matrix):
    dimension = len(matrix)
    co_fac = [[0 for _ in range(dimension)] for _ in range(dimension)]

    for i in range(dimension):
        for j in range(dimension):
            co_fac[i][j] = pow(-1, i + j)