import math

def isprime(num):
    if num == 1 or num == 0:
        return False
    if num == 2:
        return True

    if num % 2 == 0:
        return False

    for i in range(3, int(num**0.5)+1, 2):
        if num % i == 0:
            return False

    return True

def is_square(num):
    if math.floor(math.sqrt(num)) == math.sqrt(num):
        return True
    return False

def is_palindrome(num):
    if str(num) == str(num)[::-1]:
        return True
    return False


start, end = map(int, input().split())
sum_of_numbers = 0

for num in range(start,end+1):
    if is_palindrome(num):
        if isprime(num) or is_square(num):
            sum_of_numbers += num

print(sum_of_numbers)

