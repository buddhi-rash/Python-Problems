def kaprekarNumbers(p, q):
    # Write your code here
    modified_num = []
    for i in range(p, q + 1):
        str_num = str(i ** 2)
        d = len(str(i))
        if str_num == "1":
            modified_num.append("1")
            continue

        elif len(str_num) == 2:
            l = int(str_num[0])
            r = int(str_num[1])

        else:
            l = int(str_num[:-d]) if str_num[:-d] else 0
            r = int(str_num[-d:])

        if r + l == i:
            modified_num.append(str(i))

    if len(modified_num) == 0:
        print("INVALID RANGE")
        return

    print(" ".join(modified_num))
