primes = [True] * (10**6+1)
primes[0],primes[1] = False,False

for i in range(2,10**3+1):
    if primes[i]:
        for j in range(i*i,10**6+1,i):
            primes[j] = False

prime_nums = [i for i in range(len(primes)) if primes[i]]

n = int(input())
euclid = 1
for j in range(n):
    euclid *= prime_nums[j]

print(euclid+1)


