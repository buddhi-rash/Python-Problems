def isprime(num):
    if num == 0 or num == 1:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False

    for i in range(3, int(num**0.5)+1, 2):
        if num % i == 0:
            return False
    return True


start = int(input())
end = int(input())
sum = 0

for num in range(start,end+1):
    if isprime(num) and isprime((2*num) + 1):
        sum += num


print(sum)