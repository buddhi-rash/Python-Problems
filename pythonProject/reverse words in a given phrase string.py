#time complexity 26ms (97.67%)
#space complexity 16.60mb (60.10%)

class Solution:
    def reverseWords(self, s: str) -> str:
        l = s.split()
        l.reverse()
        return ' '.join(l)















