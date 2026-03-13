def bitwiseAnd(N, K):
    # Write your code here

    current_max = 0
    for i in range(N + 1):
        for j in range(i + 1, N + 1):
            num = i & j
            if num < K and current_max < num:
                current_max = num

    return current_max


















































