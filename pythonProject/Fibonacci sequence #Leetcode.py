#time complexity 30ms (89.77%)
#space complexity 16.48mb (53.78%)


class Solution:
    def fib(self, n: int) -> int:
        if n == 0:
            return 0

        fibo = [0] * (n + 1)
        fibo[0], fibo[1] = 0, 1

        for i in range(2, n + 1):
            fibo[i] = fibo[i - 1] + fibo[i - 2]

        return fibo[n]