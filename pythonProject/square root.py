#time complexity 44ms (37.48%)
#space complexity 16.48mb (63.24%)
# binary search O(logN)
class Solution:
    def mySqrt(self, x: int) -> int:
        l, r = 1, x
        while l <= r:
            m = (l + r) // 2
            if m * m == x:
                return m
            elif m * m > x:
                r = m - 1
            elif m * m < x:
                l = m + 1

        return r