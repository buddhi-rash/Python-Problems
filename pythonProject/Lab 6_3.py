# Calculating the product of given matrices
def product(mat_a, inv_b):
    product_mat = []
    for i in range(rows):
        product_row = []
        for j in range(rows):
            temp = 0
            for k in range(columns):
                add = int(mat_a[i][k]) * int(inv_b[k][j])
                temp += add
            product_row.append(temp)
        product_mat.append(product_row)
    return product_mat


# Converting mat_b into inverse
def inv(mat_b):
    inv_b = []
    for i in range(columns):
        inv_r = []
        for j in range(rows):
            temp = mat_b[j][i]
            inv_r.append(temp)
        inv_b.append(inv_r)
    return inv_b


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
        raise ValueError
    for ele in row:
        if ele.isalpha():
            raise Exception


# Checking for errors
try:
    # Inputs
    dimension = input("Enter the dimension: ").split(",")
    rows, columns = int(dimension[0]), int(dimension[1])
    int_a, int_b = [], []

# Take inputs into a matrix
# Error message if not comply

    print("Enter Matrix A: ")
    for i in range(rows):
        int_a.append(input())
        check(int_a[i], columns)
    mat_a = matrix(int_a)

    print("Enter Matrix B: ")
    for i in range(rows):
        int_b.append(input())
        check(int_b[i], columns)
    mat_b = matrix(int_b)

    inv_b = inv(mat_b)
    product_mat = product(mat_a, inv_b)

    for rows in product_mat:
        print(*rows)

except ValueError:
    print("Invalid Matrix")

except Exception:
    print("Error")
