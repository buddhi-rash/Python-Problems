#time complexity 83ms (93.31%)
#space complexity 16.63mb (13.03%)


class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:

    # Checking for 3X3 square validity
        def cell(i,j,board):
            already_seen = set()
            for k in range(3):
                for l in range(3):
                    if board[i+k][j+l] == ".":
                        continue
                    elif board[i+k][j+l] in already_seen:
                        return False
                    elif 0 < int(board[i+k][j+l]) < 10 :
                        already_seen.add(board[i+k][j+l])
                    else:
                        return False
            return True

    #check for row validity
        def row_validity(row,board):
            already_seen = set()
            for i in range(9):
                if board[row][i] == ".":
                    continue
                elif board[row][i] in already_seen:
                    return False
                elif 0 < int(board[row][i]) < 10:
                    already_seen.add(board[row][i])
                else:
                    return False
            return True

    #check for column validity
        def column_validity(column,board):
            already_seen = set()
            for i in range(9):
                if board[i][column] == ".":
                    continue
                elif board[i][column] in already_seen:
                    return False
                elif 0 < int(board[i][column]) < 10:
                    already_seen.add(board[i][column])
                else:
                    return False
            return True

    #return False if a cell is not valid
        for i in range(0,9,3):
            for j in range(0,9,3):
                if not cell(i,j,board):
                    return False


    # return False if not valid row or column
        for i in range(9):
            if not row_validity(i,board):
                return False
            if not column_validity(i,board):
                return False

        return True






