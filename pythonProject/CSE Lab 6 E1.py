# Taking the dimension inputs
row, column = map(int, input("Enter the dimension: ").split(","))


# define a mat_input function to build the matrix from the inputs and raise error if not compatible

def mat_input(row):
    # create an empty list for the new matrx
    matrix = []

    # taking inputs using a for loop
    for _ in range(row):
        new_row = list(map(int, input().split()))

        ''' we can raise an EOFError for a column compatibility errors 
        because when if there is an row compatibility error intepreter will raise an EOFError 
        so we can catch both row and column operations by an EOFError'''

        # check compatibility and raise EOFError if not compatible
        if len(new_row) != column:
            raise EOFError

        # append the row if compatible
        matrix.append(new_row)

    return matrix


# define get_transpose function to calculate the transpose matrix

def get_transpose(mat):
    # create an initial 0 matrix for transpose matrix

    transpose = [[0 for _ in range(row)] for _ in range(column)]

    # transpose the matrix
    for i in range(row):
        for j in range(column):
            transpose[j][i] = mat[i][j]

    return transpose


# define a get_product function to calculate the AB product

def get_product(matA, matB):
    # create an initial 0 matrix for product matrix
    product = [[0 for _ in range(row)] for _ in range(row)]

    # calculate the product of two matrices
    for i in range(row):
        for j in range(row):
            for k in range(column):
                product[i][j] += matA[i][k] * matB[k][j]

    return product


# check for matrix error and build the matrices A and B
try:
    print("Enter Matrix A:")
    matA = mat_input(row)

    print("Enter Matrix B:")
    matB = mat_input(row)

except EOFError:
    print("Invalid Matrix")

except Exception:
    print("Error")

else:
    # get the transpose matrix
    B_transpose = get_transpose(matB)

    # calculate the ABtranspose product
    AB_product = get_product(matA, B_transpose)

    # print the ABtranspose product
    for rows in AB_product:
        print(*rows)












