def abc(N):
    maximum = -1
    for a in range(N // 3, 2, -1):
        if ((N ** 2) - (2 * N * a)) % ((2 * N) - (2 * a)) == 0:
            b = ((N ** 2) - (2 * N * a)) // ((2 * N) - (2 * a))
            c = N - a - b
            maximum = max(maximum, a * b * c)

    return (maximum)