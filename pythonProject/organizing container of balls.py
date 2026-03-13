def organizingContainers(container):
    # Write your code here
    container_sum = list(map(sum, container))
    ball_type = 0

    while ball_type < n:
        count = 0

        for containers in container:
            count += containers[ball_type]

        ball_type += 1

        if count in container_sum:
            container_sum.remove(count)
        else:
            return "Impossible"

    return "Possible"

n = int(input().strip())

container = []

for _ in range(n):
        container.append(list(map(int, input().rstrip().split())))

        result = organizingContainers(container)