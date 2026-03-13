def prime(n):
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False

    return True


primes = [2]
for i in range(3, 10 ** 6 + 1, 2):
    if prime(i):
        primes.append(i)

cumulative_sum = [0] * (10 ** 6 + 1)
current_sum = 0
for p in primes:
    for j in range(current_sum + 1, p + 1):
        cumulative_sum[j] = cumulative_sum[current_sum]
    cumulative_sum[p] = cumulative_sum[current_sum] + p
    current_sum = p

# Read number of test cases
t = int(input().strip())
for _ in range(t):
    n = int(input().strip())
    print(cumulative_sum[n])