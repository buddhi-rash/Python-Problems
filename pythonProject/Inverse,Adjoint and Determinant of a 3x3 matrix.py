import copy
import time
from fractions import Fraction


"""Calculate determinant of a 2X2 matrix"""
def det_2(matrix):
    return matrix[0][0]*matrix[1][1] - matrix[0][1]*matrix[1][0]

"""Taking the minor of concidering element"""
def reduce_by_row(matrix,row,column):
    for j in range(3):
        matrix[j].pop(column)
    matrix.pop(row)
    return matrix

"""Calculate determinant of 3X3 matrix"""
def det_3(matrix):
    det = 0

    for j in range(3):

        #create a duplicate of the original matrix to do the changes
        intermediate = copy.deepcopy(matrix)
        co_factor = reduce_by_row(intermediate,0,j)
        det += pow((-1),(2+j))*matrix[0][j]*det_2(co_factor)
        del(intermediate,co_factor)

    return det

"""Co-Factor matrix of the given matrix"""
def co_factor(matrix):

    #create a zero matrix for the co-factor matrix
    co_fac = [[0 for i in range(3)] for j in range(3)]

    for i in range(3):
        for j in range(3):

            # create a duplicate of the original matrix to do the changes
            intermediate = copy.deepcopy(matrix)
            co_fac[i][j] = pow((-1),(2+i+j))*det_2(reduce_by_row(intermediate,i,j))
            del(intermediate)

    return co_fac

"""Transpose of a matrix"""
def transpose(matrix):

    #create a zero matrix for the transpose matrix
    tr = [[0 for i in range(3)] for j in range(3)]

    for i in range(3):
        for j in range(3):
            tr[j][i] = matrix[i][j]

    return tr

"""Calculate the Adjoint matrix"""
def adjoint(matrix):

    return(transpose(co_factor(matrix)))

"""Calculate Inverse matrix"""
def inverse(matrix):

    #create a zero matrix for the inverse matrix
    inv = [[0 for i in range(3)] for j in range(3)]

    #compute the adjoint of the matrix
    adjoint_matrix = adjoint(matrix)

    #compute the determinant of the matrix
    det = det_3(matrix)

    #check whether the matrix is singular or inversible
    if det == 0:
        raise ZeroDivisionError

    #represent fractions and compute the inverse matrix
    for i in range(3):
        for j in range(3):
            if adjoint_matrix[i][j] % det != 0:
                inv[i][j] = Fraction(adjoint_matrix[i][j],det)
            else:
                inv[i][j] = adjoint_matrix[i][j]//det

    return inv

"""Chacking for matrix validity and compatibility"""
def check(matrix):
    #check whether the given matrix is square or not
    if len(matrix) != len(matrix[0]) or len(matrix) != 3:
        raise Exception("Matrix is not a Square Matrix")

    #check for validity if the matrix
    for row in matrix:
        if len(row) != len(matrix[0]):
            raise Exception("Matrix is not valid")



time_taken = 0

while True:
    start_time = time.time()
    matrix = []
    try:

        #taking the input and create the matrix
        for _ in range(3):

            input_string = input()
            if input_string == "-1":
                raise TimeoutError
            matrix.append(list(map(int,input_string.split())))



        #compute
        check(matrix)
        inv = inverse(matrix)
        adj = adjoint(matrix)

        print("Inverse\n")
        for row in inv:
            print(*row)

        print("\nAdjoint\n")
        for row in adj:
            print(*row)

        print("\nDeterminant =",det_3(matrix))

        time_taken += round((time.time() - start_time) * (10 ** 3), 3)

    except ZeroDivisionError:
        print("Matrix is a Singular Matrix")

    except TypeError:
        print("Enter only integer values")

    except TimeoutError:
        break

    except Exception as e:
        print("Error occurred", e)

print("Execution time", time_taken, "ms")

