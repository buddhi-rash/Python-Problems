n = int(input())

def pascal(n):
    if n == 1:
        print(1)
        return

    pascal = [[1,1]]
    height = 1

    while height < n-1:
        new_row = [1] + [pascal[height-1][i] + pascal[height-1][i+1] for i in range(len(pascal[height-1])-1)] + [1]
        pascal.append(new_row)
        height += 1
    pascal = [[1]] + pascal

    for i in range(n):
        print(*pascal[i])

pascal(n)