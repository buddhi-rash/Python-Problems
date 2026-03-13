def larrysArray(A):
    # Write your code here

    def subarr_ind(array, i):
        for j in range(1, 3):
            if array[i + j] == i + 1:
                return i
        ind = array.index(i + 1)

        return ind - 2

    def rotate(A, i):
        j = subarr_ind(A, i)

        while A[j] != i + 1:
            A.insert(j + 2, A.pop(j))

    i = 0

    while i < n - 2:
        if A[i] == i + 1:
            i += 1
            continue
        rotate(A, i)

    return "YES" if A[n - 2] == A[n - 1] - 1 else "NO"

n = int(input().strip())

A = list(map(int, input().rstrip().split()))

result = larrysArray(A)
