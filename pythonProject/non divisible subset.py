def nonDivisibleSubset(k, s):
    # Write your code here
    remainings = [0] * k
    for i in s:
        remainings[i % k] += 1

    count = min(remainings[0], 1)

    for r in range(1, (k // 2) + 1):
        if r != k - r:
            count += max(remainings[r], remainings[k - r])
        else:
            count += min(remainings[r], 1)

    return count