def product(A, B):
    a, b, c = len(A), len(A[0]), len(B[0])
    product_mat = [[0 for _ in range(a)] for _ in range(c)]
    for i in range(a):
        for j in range(b):
            for k in range(c):
                product_mat[i][k] += A[i][j] * B[j][k]

    return product_mat


try:
    r1, c1 = map(int, input().split())
    matrixA = []
    for _ in range(r1):
        row = list(map(int, input().split()))
        matrixA.append(row)

    r2, c2 = map(int, input().split())
    matrixB = []
    for _ in range(r2):
        row = list(map(int, input().split()))
        matrixB.append(row)


    if c1 != r2:
        raise Exception("Invalid Input")

    prod = product(matrixA, matrixB)
    for row in prod:
        print(*row)

except Exception as e:
    print(e)




