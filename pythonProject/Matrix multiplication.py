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
