#time complexity 114ms (99.12%)
#space complexity 18.27mb (46.55%)

class Solution:
    def removeStars(self, s: str) -> str:
        outcome = []
        for c in s:
            if c is "*":
                outcome.pop()
            else:
                outcome.append(c)

        return ''.join(outcome)






























































































