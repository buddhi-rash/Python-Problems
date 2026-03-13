#time complexity 32ms (77.42%)
#space complexity 16.43 (75.20%)


class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        n, m = len(matrix), len(matrix[0])
        if n == 0 or m == 0:
            if n == 0:
                return matrix[0]
            return [matrix[i][0] for i in range(n + 1)]

        def circle(row, column, reduce, spiral_list):
            # fd
            for j in range(m - reduce):
                spiral_list.append(matrix[row][j + column])
            # dw
            for i in range(1, n - reduce):
                spiral_list.append(matrix[row + i][column + m - reduce - 1])
            # bd
            if n - reduce > 1:
                for j in range(m - reduce - 2, -1, -1):
                    spiral_list.append(matrix[row + n - reduce - 1][j + column])
            # up
            if m - reduce > 1:
                for i in range(n - reduce - 2, 0, -1):
                    spiral_list.append(matrix[row + i][column])

        spiral_list = []
        reduce = 0
        while reduce < min(n, m):
            circle(reduce // 2, reduce // 2, reduce, spiral_list)
            reduce += 2
        return spiral_list

#time complexity 23ms (98.92%)
#space complexity 16.55 (36.05%)

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        if not matrix or not matrix[0]:
            return []

        n, m = len(matrix), len(matrix[0])
        top, bottom, left, right = 0, n - 1, 0, m - 1
        spiral_list = []

        while top <= bottom and left <= right:
            # Traverse from left to right
            for j in range(left, right + 1):
                spiral_list.append(matrix[top][j])
            top += 1

            # Traverse downwards
            for i in range(top, bottom + 1):
                spiral_list.append(matrix[i][right])
            right -= 1

            if top <= bottom:
                # Traverse from right to left
                for j in range(right, left - 1, -1):
                    spiral_list.append(matrix[bottom][j])
                bottom -= 1

            if left <= right:
                # Traverse upwards
                for i in range(bottom, top - 1, -1):
                    spiral_list.append(matrix[i][left])
                left += 1

        return spiral_list

