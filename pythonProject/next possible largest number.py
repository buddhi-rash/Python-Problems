def biggerIsGreater(w):
    # Write your code here
    w = list(w)

    i = len(w) - 1
    while i > 0 and w[i] <= w[i - 1]:
        i -= 1

    if i == 0:
        return "no answer"

    j = len(w) - 1
    while w[i - 1] >= w[j]:
        j -= 1

    w[i - 1], w[j] = w[j], w[i - 1]

    w[i:] = w[i:][::-1]

    return "".join(w)