import sys

sys.set_int_max_str_digits(6000)

a, b = 1, 1
length = 1
fib = [1]

for i in range(3, 24000):
    a, b = b, b + a
    if len(str(b)) > length:
        length += 1
        fib.append(i)

t = int(input())
for _ in range(t):
    n = int(input())
    print(fib[n - 1])