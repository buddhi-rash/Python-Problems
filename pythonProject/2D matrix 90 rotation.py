#time complexity 36ms (74.71%)
#space complexity 16.52mb (37.57%)


class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix[0])
        k = n - 1

        middle = n // 2

        if n % 2 == 1:
            middle += 1

        for row in matrix:
            for i in range(middle):
                row[i], row[k - i] = row[k - i], row[i]

        for i in range(k):
            for j in range(k - i):
                matrix[i][j], matrix[k - j][k - i] = matrix[k - j][k - i], matrix[i][j]

        return matrix


#time complexity 35ms (78.78%)
#space complexity 16.58mb (37.57%)

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """

        nr = len(matrix)

        for i in range(nr):
            for j in range(i):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for i in matrix:
            i.reverse()









