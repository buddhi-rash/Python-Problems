def complementary(parent,child):
    if parent in ["G", "C"] and child in ["G", "C"]:
        return True
    if parent in ["A", "T"] and child in ["A", "T"]:
        return True
    return False

parent = input()
child = input()

mutation_score = 0

for i in range(len(parent)):
    if child[i] == "_":
        mutation_score += 6
    elif child[i] != parent[i]:
        if complementary(parent[i],child[i]):
            mutation_score += 2
        else:
            mutation_score += 4

print(mutation_score)


