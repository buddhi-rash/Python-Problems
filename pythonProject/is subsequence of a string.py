#time complexity 30ms (89.53%)
#space complexity 16.46mb (95.26%)

class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        top, bottom = 0, 0
        while top < len(s) and bottom < len(t):
            if s[top] == t[bottom] and bottom >= top:
                top += 1
            bottom += 1
        return True if top == len(s) else False



































