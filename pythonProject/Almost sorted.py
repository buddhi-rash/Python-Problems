def almostSorted(arr):
    # Write your code here
    reference = arr.copy()
    reference.sort()

    def swap(arr, l, r):
        new_arr = arr.copy()
        new_arr[l], new_arr[r] = new_arr[r], new_arr[l]

        if new_arr == reference:
            print("yes")
            print("swap", str(l + 1), str(r + 1))
            return True

    def rev(arr, l, r):
        new_arr = arr[:l] + arr[l:r + 1][::-1] + arr[r + 1:]
        if new_arr == reference:
            print("yes")
            print("reverse", str(l + 1), str(r + 1))
            return True

    if reference == arr:
        print("yes")

    l, r = 0, len(arr) - 1

    while l < r - 1 and arr[l] < arr[l + 1]:
        l += 1

    while r > l and arr[r] > arr[r - 1]:
        r -= 1

    if swap(arr, l, r):
        return
    elif rev(arr, l, r):
        return
    print("no")


if __name__ == '__main__':
    n = int(input().strip())

    arr = list(map(int, input().rstrip().split()))

    almostSorted(arr)