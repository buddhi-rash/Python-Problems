#time complexity 785ms (61.07%)
#space complexity 32.36mb (96.89%)

class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        fl,sl = float('inf'),float('inf')

        for n in nums:
            if n <= fl:
                fl = n
            elif n <= sl:
                sl = n
            else:
                return True
        return False
















