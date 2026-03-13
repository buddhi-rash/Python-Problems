def matrix_product(A, B):
    if len(A[0]) != len(B):
        raise ValueError
    p, q, r = len(A), len(A[0]), len(B[0])
    result = [[0]*r for _ in range(p)]

    for i in range(p):
        for j in range(r):
            for k in range(q):
                result[i][j] += A[i][k] * B[k][j]

    return result


n, m = map(int,input().split())
matA = []
for _ in range(n):
    matA.append(list(map(int,input().split())))

n, m = map(int,input().split())
matB = []
for _ in range(n):
    matB.append(list(map(int,input().split())))

print(matrix_product(matA,matB))

