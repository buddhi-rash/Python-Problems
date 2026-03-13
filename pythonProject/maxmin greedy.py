def maxMin(k, arr):
    # Write your code here
    arr.sort()
    l = 0
    r = l + k
    mini = arr[-1]

    while r <= len(arr):
        diff = arr[r - 1] - arr[l]
        mini = min(diff, mini)

        l += 1
        r += 1

    return mini



n = int(input().strip())

k = int(input().strip())

arr = []

for _ in range(n):
    arr_item = int(input().strip())
    arr.append(arr_item)

result = maxMin(k, arr)


