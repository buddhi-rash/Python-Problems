#time complexity 39ms (65.41%)
#space complexity 16.47mb (74.76%)

class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        greatest = max(candies)
        out = [True] * len(candies)
        for i in range(len(candies)):
            if candies[i] + extraCandies < greatest:
                out[i] = False

        return out


#time complexity 37ms (77.97%)
#space complexity 16.49mb (74.76%)

class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_amount = max(candies)
        return [x + extraCandies >= max_amount for x in candies]
















