def horizontal(matrix):
    for i in range(3):
        if matrix[i][0] == 0:
            continue
        if matrix[i][0] == matrix[i][1] == matrix[i][2]:
            return True
    return False


def verticle(matrix):
    for i in range(3):
        if matrix[0][i] == 0:
            continue
        if matrix[0][i] == matrix[1][i] == matrix[2][i]:
            return True
    return False

def diagonal(matrix):
    if matrix[1][1] == 0:
        return False

    if matrix[0][0] == matrix[1][1] == matrix[2][2]:
        return True
    if matrix[0][2] == matrix[1][1] == matrix[2][0]:
        return True
    return False

def win(matrix):
    if horizontal(matrix) or verticle(matrix) or diagonal(matrix):
        return True
    return False



def tic_tac_toe():
    player = ["X", "O"]
    tic_tac_toe = [[0 for _ in range(3)] for _ in range(3)]
    current_player = 1

    for _ in range(9):
        index = int(input())
        row,column = index // 3, index % 3-1


        if index == 3:
            row,column = 0,2
        if index == 6:
            row,column = 1,2
        if index == 9:
            row,column = 2,2

        tic_tac_toe[row][column] = player[current_player - 1]

        print(*tic_tac_toe)

        if win(tic_tac_toe):
            return (f"player {current_player} win")
        if current_player == 1:
            current_player = 2
        else:
            current_player = 1
    return ("Draw")

print(tic_tac_toe())


