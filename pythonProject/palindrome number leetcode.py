#time complexity 40ms (96.25%)
#space complexity 16.42mb (83.26%)

class Solution:
    def isPalindrome(self, x: int) -> bool:
        return True if str(x) == str(x)[::-1] else False