def surfaceArea(A):
    # Write your code here
    H = len(A)
    W = len(A[0])

    A_1 = 0
    for rows in A:
        A_1 += 4 * sum(rows)

    for i in range(W):
        for j in range(H):

            if j < H - 1:
                A_1 -= 2 * min(A[j][i], A[j + 1][i])
            if i < W - 1:
                A_1 -= 2 * min(A[j][i], A[j][i + 1])

    A_1 += W * H * 2

    return A_1
