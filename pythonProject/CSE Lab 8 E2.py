INPUT_FILE_NAME = input()
########################################################################################
# Do not change anything above this line
########################################################################################

# Use INPUT_FILE_NAME variable to read the file instead of 'matrix_data.txt'
# Enter your code here

"""define a get matrix function to get the raw inputs and create a matrix"""


def get_matrix(dimension, infos, i):
    matrix = []
    for j in range(dimension):
        # split the row details and update the matrix 2D list
        row = list(map(int, infos[i + j + 1].split(",")))
        matrix.append(row)

    # return matrix as a 2D list
    return matrix


"""define a minor matrix to calculate and return the minor matrix of a given element of a matrix"""


def minor(matrix, i, j):
    # get the size of the original matrix and the dimensions of the minor matrix
    size = len(matrix)
    dimension = size - 1

    # create a 0 2D matrix to represent the minor matrix
    minor_matrix = [[0 for _ in range(dimension)] for _ in range(dimension)]
    minor_row, minor_column = 0, 0

    # iterste through the original matrix and get the minor matrix of the given element
    for row in range(size):

        # continue if the element is on the considering element row
        if row == i:
            continue
        for column in range(size):

            # continue if the element is on the considering element column
            if column == j:
                continue

            # update the minor matrix
            minor_matrix[minor_row][minor_column] = matrix[row][column]
            minor_column += 1

        # set the column and row indexes
        minor_column = 0
        minor_row += 1

    # return the minor matrix
    return minor_matrix


"""create a recursive function to calculate the determinant of a matrix"""


def determinant(matrix):
    dimension = len(matrix)

    det = 0

    # implement the base case of the recursive function when 1X1 matrix given return the only element
    if dimension == 1:
        return matrix[0][0]

    # implement the recursive case calculate the determinant using the minors of the all elements in the first row
    else:
        for j in range(dimension):
            det += pow(-1, j + 2) * matrix[0][j] * determinant(minor(matrix, 0, j))

    return det


"""define a co_factor_matrix function to calculate the cofactor matrix of a matrix"""


def co_factor_matrix(matrix):
    dimension = len(matrix)
    co_fac = [[0 for _ in range(dimension)] for _ in range(dimension)]

    # calculate and update the cofactor matrix using the determinants of the minor matrices of the all elements
    for i in range(dimension):
        for j in range(dimension):
            co_fac[i][j] = pow(-1, i + j + 2) * determinant(minor(matrix, i, j))

    # return the cofactor matrix of a given matrix
    return co_fac


"""define a transpose function to get the transpose of a matrix"""


def transpose(matrix):
    dimension = len(matrix)
    trans = [[0 for _ in range(dimension)] for _ in range(dimension)]

    # iterate through the matrix and get the transpose of the matrix
    for i in range(dimension):
        for j in range(dimension):
            trans[j][i] = matrix[i][j]

    return trans


"""define a inverse function to get the inverse of a matrix"""


def inverse(matrix):
    dimension = len(matrix)
    inv_matrix = [[0 for _ in range(dimension)] for _ in range(dimension)]

    # get the adjoint matrix of the given matrix using the transpose and cofactor matrix funtions
    adjoint_matrix = transpose(co_factor_matrix(matrix))

    # get the determinant of the matrix
    matrix_det = determinant(matrix)

    # iterate through every element of the adjoint matrix and devide them from the determinant
    for i in range(dimension):
        for j in range(dimension):

            # python takes -0.0 and 0.0 as two distinct values therefore to avoid that if the adjoint matrix element is 0 continue to the next step
            if adjoint_matrix[i][j] == 0:
                continue

            inv_matrix[i][j] = float(adjoint_matrix[i][j] / matrix_det)

    return inv_matrix


"""define a display matrix to print the inverse of a given matrix"""


def display_matrix(matrix, matrix_index):
    print(f"Inverse of Matrix {matrix_index}:")

    # iterate through the parametric matrix and print the rows to the format by 7:2
    for row in matrix:
        print("".join(f"{elem:7.2f}" for elem in row))

    return


################################################################################

################################################################################

# open the source file from the name given from the user input
source_file = open(INPUT_FILE_NAME, "r")

# read the first line of the source file and get the number of matrices in the file
number_of_matrices = int(source_file.readline())

# create an empty list for the details in the source file
infos = []

# iterate through the source file and update the infos list
for lines in source_file:
    infos.append(lines.strip("\n"))

# set an index i = 0 to keep track of the matrix indexes in the infos list
i = 0

# get the inverse matrix for the number of matrices in the testcase
for matrix_index in range(number_of_matrices):
    # get the dimension of the concidering matrix
    dimension = int(infos[i])

    # get the matrix
    matrix = get_matrix(dimension, infos, i)

    # calculate the inverse of the matrix
    inverse_matrix = inverse(matrix)

    # display the inverse matrix of the given matrix
    display_matrix(inverse_matrix, matrix_index + 1)

    # update the index accordingto the matrix size
    i += dimension + 1
