def isValid(s):
    # Write your code here
    count_map = {}

    for ele in s:
        if ele in count_map:
            count_map[ele] += 1
        else:
            count_map[ele] = 1
    differences = 0

    counts = list(count_map.values())
    ref = min(counts)

    if ref == 1 and counts.count(ref) == 1:

        if len(set(counts)) == 2:
            return "YES"

    for i in range(len(counts)):
        if counts[i] == ref:
            continue
        elif counts[i] == ref + 1:
            differences -= 1

        elif counts[i] > ref:
            return "NO"

        if differences == -2:
            return "NO"

    return "YES"




s = input()

result = isValid(s)


