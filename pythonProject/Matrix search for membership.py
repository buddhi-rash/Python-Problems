#time complexity 50ms (26.46%)
#space complexity 17.05(54.14%)


class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1

        # search for the row
        while top <= bottom:
            mid = (top + bottom) // 2
            middle_value = matrix[mid][0]
            if middle_value == target:
                return True
            elif middle_value < target:
                top = mid + 1
            elif middle_value > target:
                bottom = mid - 1

        row = (top + bottom) // 2

        # search for item in columnwise
        while left <= right:
            mid = (left + right) // 2
            middle_value = matrix[row][mid]
            if middle_value == target:
                return True
            elif middle_value < target:
                left = mid + 1
            elif middle_value > target:
                right = mid - 1
        return False


#time complexity 46ms (54.11%)
#space complexity 17.11(17.98%)

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1

        # search for the row
        while top <= bottom:
            mid = (top + bottom) // 2
            middle_value = matrix[mid][0]
            if middle_value == target:
                return True
            elif middle_value < target <= matrix[mid][-1]:
                row = mid
                break
            elif middle_value < target:
                top = mid + 1
            elif middle_value > target:
                bottom = mid - 1
        else:
            return False

            # search for item in columnwise
        while left <= right:
            mid = (left + right) // 2
            middle_value = matrix[row][mid]
            if middle_value == target:
                return True
            elif middle_value < target:
                left = mid + 1
            elif middle_value > target:
                right = mid - 1
        return False


