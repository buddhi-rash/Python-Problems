#time complexity 507ms (79.66%)
#space complexity 29.23mb (85.71%)

class Solution:
    def maxArea(self, height: list[int]) -> int:
        start, end = 0, len(height) - 1
        maxVolume = 0

        while start < end:
            limit = min(height[start], height[end])
            vol = limit * (end - start)
            if vol > maxVolume:
                maxVolume = vol
            if height[start] < height[end]:
                start += 1
            else:
                end -= 1

        return maxVolume






































