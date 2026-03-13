def plusminus(arr):
    p_c, n_c, null = 0, 0, 0
    for i in arr:
        if i > 0:
            p_c += 1
        elif i < 0:
            n_c += 1
        else:
            null += 1

    ele = len(arr)

    print("Positive Ratio", "{:.6f}".format(p_c / ele), "\n"
          "Negative Ratio", "{:.6f}".format(n_c / ele), "\n"
          "Zero Ratio", "{:.6f}".format(null / ele))

number = int(input())

arr = eval(input())

plusminus(arr)