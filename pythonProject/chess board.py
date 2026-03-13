def possible_moves(coordinates, piece):
    row, column = coordinates[0], coordinates[1]
    moves = []

    # Define directions for each piece
    directions = {
        'q': [(-1, -1), (-1, 1), (1, -1), (1, 1), (-1, 0), (1, 0), (0, -1), (0, 1)],
        'b': [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    }

    for direction in directions[piece]:
        row_step, col_step = direction
        new_row, new_col = row + row_step, column + col_step
        while 1 <= new_row <= 8 and 1 <= new_col <= 8:
            moves.append((new_row, new_col))
            new_row += row_step
            new_col += col_step

    return moves


queen = list(map(int, input().split()))
bishop = list(map(int, input().split()))

q_moves = set(possible_moves(queen, 'q'))
b_moves = set(possible_moves(bishop, 'b'))

safe_b_moves = b_moves.difference(q_moves)
print(len(safe_b_moves))
