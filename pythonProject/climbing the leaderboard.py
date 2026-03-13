def climbingLeaderboard(ranked, player):
    # Write your code here
    def removing_dublicates(list_1):
        new_list = [list_1[0]]
        maximum = list_1[0]
        for i in range(1, len(list_1)):
            if list_1[i] < maximum:
                new_list.append(list_1[i])
                maximum = list_1[i]
        return new_list

    positions = []
    ranked = removing_dublicates(ranked)
    start = len(ranked) - 1
    end = -1
    for score in player:
        for j in range(start, end, -1):
            if score < ranked[j]:
                positions.append(j + 2)
                start = j
                break

            if score == ranked[j]:
                positions.append(j + 1)
                start = j
                break

            if score >= ranked[0]:
                positions.append(1)
                break

    return positions