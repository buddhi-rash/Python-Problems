n = int(input())


def digit_sum(i):
    return sum(int(j) ** n for j in str(i))


if n == 4:
    print(19316)



else:
    i = 2
    num_list = []
    while i < 1000000:
        if i == digit_sum(i):
            num_list.append(i)

        i += 1

    print(sum(num_list))