#time complexity 24ms (97.99%)
#space complexity 16.39mb (91.90%)


class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0 or n == 1:
            return n

        tribo = [0]*(n+1)

        tribo[0],tribo[1],tribo[2] = 0,1,1

        for i in range(3,n+1):
            tribo[i] = tribo[i-1] + tribo[i-2] + tribo[i-3]

        return tribo[n]