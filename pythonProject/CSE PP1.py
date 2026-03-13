students = list(input().split())
intermediate = students.copy()
arrangements = list(input().split())

for i in range(len(arrangements)):
    direction = arrangements[i][0]
    if direction == "L":
        step = 1
    else:
        step = -1

    steps = int(arrangements[i][1])

    index = intermediate.index(students[i])
    element = intermediate.pop(index)
    intermediate.insert(index+(step*steps),students[i])

print(*[intermediate.index(i)+1 for i in students])