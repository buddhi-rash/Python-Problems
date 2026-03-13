import math

n = int(input())

s = 0
for i in range(1, n + 1):
    num = pow(i, i, 10 ** 10)
    s = (s + num) % (10 ** 10)

s = int(str(s)[-10:])
print(s)