def product(mat_a, mat_b):
    product_mat = []
    for i in range(rows_a):
        product_row = []
        for j in range(columns_b):
            temp = 0
            for k in range(rows_b):
                add = int(mat_a[i][k]) * int(mat_b[k][j])
                temp += add
            product_row.append(int(temp))
        product_mat.append(product_row)
    return product_mat


# Creating matrix as 2D list
def matrix(list_1):
    mat = []
    for rows in list_1:
        elements = rows.split()
        mat_row = []
        for ele in elements:
            mat_row.append(ele)
        mat.append(mat_row)
    return mat


# Checking for invalid matrices
def check(row, columns):
    row = row.split()
    if columns != len(row):
        raise ValueError("Invalid input. Ensure correct number of values.")

    for ele in row:
        if ele.isalpha():
            raise ValueError("Invalid input. Values are not numeric.")


# Checking for errors
try:
    # Inputs
    dimension = input().split()
    rows_a, columns_a = int(dimension[0]), int(dimension[1])
    int_a = []

    # Take inputs into a matrix

    for i in range(rows_a):
        int_a.append(input())
        check(int_a[i], columns_a)
    mat_a = matrix(int_a)

    # Inputs
    dimension = input().split()
    rows_b, columns_b = int(dimension[0]), int(dimension[1])
    if columns_a != rows_b:
        raise ValueError("Matrix multiplication is not possible due to dimension mismatch.")

    int_b = []

    # Take inputs into a matrix

    for i in range(rows_b):
        int_b.append(input())
        check(int_b[i], columns_b)
    mat_b = matrix(int_b)

    product_mat = product(mat_a, mat_b)

    for rows in product_mat:
        print(*rows)

except ValueError as e:
    print("Error:", e)

