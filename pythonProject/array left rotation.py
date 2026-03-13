def rotateLeft(d, arr):
    # Write your code here
    def rotate(arr):
        arr.append(arr.pop(0))

    rots = d % len(arr)
    for _ in range(rots):
        rotate(arr)

    return arr