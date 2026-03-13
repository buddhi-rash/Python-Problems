def is_hamming(num):
    divisor = 2

    while num > 1:
        if num % divisor == 0:
            num //= divisor
        else:
            divisor += 1

        if divisor == 6:
            return False

    return True

p,q = map(int, input().split())

sum = 0

for i in range(p,q+1):
    if is_hamming(i):
        sum += i

print(sum)











