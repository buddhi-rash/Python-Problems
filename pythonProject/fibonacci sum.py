#sum of fibocci numbers

def fib(n):
    a = 0
    b = 1
    fib_list = [0, 1]
    for i in range(2, n):
        ele = a+b
        fib_list.append(ele)
        a = b
        b = ele
    return fib_list

def sum(a, b, fib_list):
    sum = 0
    for i in range(a-1, b):
        sum += fib_list[i]
    return sum

a = int(input())
b = int(input())

x = fib(b)
print(sum(a, b, x))