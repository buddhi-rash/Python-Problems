import math
def is_prime(n):
    if n == 0 or n == 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3,int(math.sqrt(n))+1,2):
        if n % i == 0:
            return False
    return True

while True:
    n = int(input())
    if n < 0:
        break
    print(is_prime(n))
#999999999989