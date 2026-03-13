primes = [True] * (10**8+1)
primes[0], primes[1] = False, False

for i in range(2,10**4+1):
    if primes[i]:
        for j in range(i*i, 10**8+1, i):
            primes[j] = False

prime_numbers = [i for i in range(10**8+1) if primes[i]]
index, count = 0, 0
prime_product = ""

number = int(input())

while number > 1:
    if number % prime_numbers[index] == 0:
        count += 1
        number //= prime_numbers[index]
    else:
        if count > 1:
            prime_product += str(prime_numbers[index])+"^"+str(count)+" X "
        elif count == 1:
            prime_product += str(prime_numbers[index])+" X "

        count = 0
        index += 1

if count > 1:
    prime_product += str(prime_numbers[index]) + "^" + str(count)
elif count == 1:
    prime_product += str(prime_numbers[index])



print(prime_product)
