def absolutePermutation(n, k):
    # Write your code here
    if k == 0:
        return [i for i in range(1, n + 1)]

    # If n is not divisible by 2k, it's impossible to form the permutation
    if n % (2 * k) != 0:
        return [-1]

    perm = []
    for i in range(1, n + 1):
        if (i - 1) // k % 2 == 0:
            perm.append(i + k)
        else:
            perm.append(i - k)

    return perm