#Matrix Type

#Zero matrix

def zero(mat):
    zero_mat = True
    for rows in mat:
        for ele in rows:
            if ele != 0:
                zero_mat = False
                break

    return zero_mat


#Diagonal matrix

def diagonal(mat):
    diag = True
    for i in range(len(mat)):
        for k in range(len(mat)):
            if i == k:
                continue
            if mat [i][k] != 0:
                diag = False
                break

    return diag

#Upper Triangular

def low(mat):
    low = True
    for i in range(len(mat)):
        k = 1
        while k+i < len(mat):
            if mat [i][k+i] != 0:
                low = False
                break
            k += 1

    return low


#Lower Triangular

def up(mat):
    up = True
    for i in range(len(mat)):
        k = -1
        while k + i >= 0:
            if mat[i][k + i] != 0:
                up = False
                break
            k -= 1

    return up

try:
    dim = int(input("Enter N:\n"))
    if dim > 8:
        exit()
    print("Enter the matrix:")
    mat = []
    for i in range(dim):
        row = list(map(int, input().split()))
        mat.append(row)

    type = 5

    if up(mat):
        type = 1
    if low(mat):
        type = 2
    if diagonal(mat):
        type = 3
    if zero(mat):
        type = 4

    print("Answer:"+str(type))

except Exception:
    print("Error")