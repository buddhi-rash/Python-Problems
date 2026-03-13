#time complexity 36ms (46.89%)
#space complexity 16.47mb (55.56%)


class Solution:
    def climbStairs(self, n: int) -> int:
        onestairs, twostairs = 1, 0

        for i in range(n):
            steps = onestairs + twostairs
            twostairs = onestairs
            onestairs = steps

        return steps