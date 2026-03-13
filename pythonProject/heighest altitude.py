#time complexity 39ms (51.08%)
#space complexity 16.45mb (70.78%)

class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        heightst = 0
        current = 0
        for c in gain:
            current += c
            heightst = max(current,heightst)

        return heightst































































































