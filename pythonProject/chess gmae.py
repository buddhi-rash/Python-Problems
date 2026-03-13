def possible_moves(coordinates, chr):
    moves = []
    row, column = coordinates[0], coordinates[1]
    while row > 1 and column > 1:
        row -= 1
        column -= 1
        moves.append((row, column))

    row, column = coordinates[0], coordinates[1]
    while row > 1 and column <= 7:
        row -= 1
        column += 1
        moves.append((row, column))

    row, column = coordinates[0], coordinates[1]
    while row <= 7 and column > 1:
        row += 1
        column -= 1
        moves.append((row, column))

    row, column = coordinates[0], coordinates[1]
    while row <=7 and column <= 7:
        row += 1
        column += 1
        moves.append((row, column))

    if chr == "q":
        r_list = [(coordinates[0], c) for c in range(1, 9)]
        c_list = [(r, coordinates[1]) for r in range(1, 9)]
        moves.extend(r_list)
        moves.extend(c_list)
    elif chr == "b":
        pass

    return moves


queen = list(map(int, input().split()))
bishop = list(map(int, input().split()))

q_moves = set(possible_moves(queen, "q"))
b_moves = set(possible_moves(bishop, "b"))

loosing_moves = q_moves.intersection(b_moves)
print(len(b_moves-loosing_moves))