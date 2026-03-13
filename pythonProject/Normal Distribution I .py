import math


def prob(x):
    return (1 + math.erf((x - u) / (sigma * math.sqrt(2)))) * 0.5


u, sigma = list(map(int, input().split()))
x = float(input())
w, y = list(map(int, input().split()))

p_1 = prob(x)
p_2 = prob(y) - prob(w)

print(round(p_1, 3))
print(round(p_2, 3))