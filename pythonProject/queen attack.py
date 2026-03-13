def queensAttack(n, k, r_q, c_q, obstacles):
    # Write your code here
    directions = [
        (0, 1),  # right
        (0, -1),  # left
        (1, 0),  # up
        (-1, 0),  # down
        (1, 1),  # up-right
        (1, -1),  # up-left
        (-1, 1),  # down-right
        (-1, -1)  # down-left
    ]

    # Convert the list of obstacles to a set for O(1) lookups
    obstacle_set = set((r, c) for r, c in obstacles)

    attackable_squares = 0

    # Check each direction
    for dr, dc in directions:
        current_r, current_c = r_q, c_q

        while True:
            current_r += dr
            current_c += dc

            if not (1 <= current_r <= n and 1 <= current_c <= n):
                break  # Out of bounds

            if (current_r, current_c) in obstacle_set:
                break  # Obstacle encountered

            attackable_squares += 1

    return attackable_squares