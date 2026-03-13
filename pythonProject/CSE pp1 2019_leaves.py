import math


def fibo(n):
    fibos = [1]
    f_f = 0
    f_s = 1
    for _ in range(1, n):
        n_f = f_f + f_s
        f_f = f_s
        f_s = n_f
        fibos.append(n_f)
    return fibos


def distance(fibos):
    distance = 0
    for rotates in fibos:
        distance += math.sqrt(rotates)

    return round(distance, 3)


seconds = int(input())
fibos = fibo(seconds)
print(distance(fibos))



