#prime numbers

#defining a prime function

def find_prime_numbers(n):
    non_primes = "2"

    for i in range(2, n):
        prime = False
        if i % 2 == 0:
            prime = True
            continue
        for j in range(3, int(i**0.5)+1):
            if i % j == 0:
                prime = True
                break
        if not prime:
            non_primes = non_primes+" "+str(i)
    return non_primes

num = int(input())
if num >2:
    print(find_prime_numbers(num))