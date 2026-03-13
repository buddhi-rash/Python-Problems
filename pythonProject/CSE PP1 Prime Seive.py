import time

n = int(input())
N = int(input())

primes = [True] * (n+1)
primes[0], primes[1] = False, False
for i in range(2,int(n**0.5)+1):
    if primes[i]:
        for j in range(i*i,n+1,i):
            primes[j] = False

prime_nums = [i for i in range(n+1) if primes[i]]
print(len(prime_nums))
if N > len(prime_nums):
    print("index out of range")
else:
    print(prime_nums[N-1])
