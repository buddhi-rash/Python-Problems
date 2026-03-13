def isprime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


def decimal(s):
    s = s[::-1]
    base = 1
    decimal_num = 0
    for binary in s:
        decimal_num += base * int(binary)
        base *= 2

    return decimal_num


number_list = []

while True:
    n = int(input())
    if n <= 0:
        break
    number_list.append(n)

binary = ""
primes = []
for num in number_list:
    if isprime(num):
        primes.append(num)
        binary += "1"
    else:
        binary += "0"

decimal_num = decimal(binary)
count, minprime, maxprime = len(primes), min(primes), max(primes)

print(decimal_num + count + maxprime - minprime)