#time complexity 527ms (21.09%)
#space complexity 21.36mb (67.56%)

class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        rowhash,columnhash = {},{}
        n = len(grid)
        for i in range(n):
            column = []
            for j in range(n):
                column.append(grid[j][i])

            rowhash[i] = grid[i]
            columnhash[i] = column

        count = 0
        for row in rowhash.values():
            for column in columnhash.values():
                if row == column:
                    count += 1
        return count

#time complexity 495ms (35.36%)
#space complexity 21.36mb (67.56%)

class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        rowhash, columnhash = {}, {}
        n = len(grid)
        for i in range(n):
            rowhash[i] = tuple(grid[i])

        for i in range(n):
            column = tuple(grid[j][i] for j in range(n))
            columnhash[i] = column

        count = 0
        for row in rowhash.values():
            for column in columnhash.values():
                if row == column:
                    count += 1
        return count





























































































