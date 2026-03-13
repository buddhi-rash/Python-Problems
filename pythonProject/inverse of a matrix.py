from fractions import Fraction
import time


'''Crate a minor function to get the minor of an element of a matrix'''
def minor(matrix,i,j):
    size = len(matrix)
    dimension = size - 1
    minor_matrix = [[0 for _ in range(dimension)] for _ in range(dimension)]
    minor_row, minor_column = 0, 0
    for row in range(size):
        if row == i:
            continue
        for column in range(size):
            if column == j:
                continue
            minor_matrix[minor_row][minor_column] = matrix[row][column]
            minor_column += 1
        minor_column = 0
        minor_row += 1

    return minor_matrix


'''Create a determinant function to recursively calculate the determinant of a matrix'''
def determinant(matrix):
    dimension = len(matrix)
    det = 0
    if dimension == 1:
        return matrix[0][0]
    else:
        for j in range(dimension):
            det += pow(-1, j+2)*matrix[0][j]*determinant(minor(matrix, 0, j))
    return det


'''Create a co_factor_matrix to calculate the co_factor matrix of a given matrix'''
def co_factor_matrix(matrix):
    dimension = len(matrix)
    co_fac = [[0 for _ in range(dimension)] for _ in range(dimension)]

    for i in range(dimension):
        for j in range(dimension):
            co_fac[i][j] = pow(-1, i + j + 2) * determinant(minor(matrix, i, j))

    return co_fac


'''Create a transpose function to return the transpose of a matrix'''
def transpose(matrix):
    dimension = len(matrix)
    trans = [[0 for _ in range(dimension)] for _ in range(dimension)]

    for i in range(dimension):
        for j in range(dimension):
            trans[j][i] = matrix[i][j]

    return trans

'''Create a inverse function to Calculate and return the inverse of a matrix'''
def inverse(matrix):
    dimension = len(matrix)
    inv_matrix = [[0 for _ in range(dimension)] for _ in range(dimension)]

    adjoint_matrix = transpose(co_factor_matrix(matrix))
    matrix_det = determinant(matrix)
    if matrix_det == 0:
        raise ZeroDivisionError

    for i in range(dimension):
        for j in range(dimension):
            if adjoint_matrix[i][j] % matrix_det != 0:
                inv_matrix[i][j] = Fraction(adjoint_matrix[i][j],matrix_det)
            else:
                inv_matrix[i][j] =adjoint_matrix[i][j]// matrix_det

    return inv_matrix

'''Take the user inuputs and create the 2D list for the matrix'''
dimension = int(input())

matrix = []

for _ in range(dimension):
    row = list(map(int,input().split()))
    matrix.append(row)

'''calculate the inverse and print the output'''
try:
    inv = inverse(matrix)
    for row in inv:
        print(*row)
except ZeroDivisionError:
    print("Singular Matrix")

