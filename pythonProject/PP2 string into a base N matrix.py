def create_empty_matrix(row,string):
    n = len(string)
    column = n // row
    if n % row != 0:
        column += 1

    return [[0 for j in range(column)] for i in range(row)]


def string_base_matrix(matrix,string):
    string_index = 0
    for i in range(len(matrix[0])):
        for j in range(len(matrix)):
            if string_index >= len(string):
                matrix[j][i] = "*"
            else:
                matrix[j][i] = string[string_index]
            string_index += 1
    return matrix

def print_output(matrix):
    string = ""
    for line in matrix:
        string += "".join(line)
    return string


string = input()
base = int(input())

empty_matrix = create_empty_matrix(base,string)
base_n_matrix = string_base_matrix(empty_matrix,string)
print(print_output(base_n_matrix))