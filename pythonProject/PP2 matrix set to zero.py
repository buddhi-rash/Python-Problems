from copy import deepcopy


def set_row_to_zero(matrix,row):
    for column in range(len(matrix[0])):
        matrix[row][column] = 0


def set_column_to_zero(matrix,column):
    for row in range(len(matrix)):
        matrix[row][column] = 0

def mat_input(file_name):
    source_file = open(file_name,"r")
    matrix = []
    for lines in source_file:
        row = list(map(int, lines.split()))
        matrix.append(row)
    return matrix

def alter_matrix(matrix):
    zero_indexes = []
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] == 0:
                zero_indexes.append((i,j))

    for i,j in zero_indexes:
        set_row_to_zero(matrix, i)
        set_column_to_zero(matrix, j)

    return matrix

#file_name = input()
matrix = [[1,2,3,4,5],[2,0,6,3,8],[1,2,5,8,0],[9,9,9,9,0],[1,2,3,4,5]]
print(alter_matrix(matrix))
