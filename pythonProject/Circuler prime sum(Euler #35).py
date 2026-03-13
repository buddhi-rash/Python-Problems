# Enter your code here. Read input from STDIN. Print output to STDOUT
n = int(input())

primes = [True] * (n + 1)
primes[0], primes[1] = False, False

for i in range(2, int(n ** 0.5) + 1):
    if primes[i]:
        for j in range(i ** 2, n + 1, i):
            primes[j] = False

p_l = [2, 3, 5, 7]

for k in range(10, n):
    if primes[k]:
        length = len(str(k))
        num = str(k)
        count = 0
        for x in range(length):
            s = num[0]
            num = num[1:]
            num = num + s
            if primes[int(num)]:
                count += 1
            else:
                break
        if count == length:
            p_l.append(k)

print(sum(p_l))