#time complexity 256ms (92.50%)
#space complexity 26.33mb (10.36%)

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        lp, rp = [1], [1]
        prodl, prodr = 1, 1
        limit = len(nums)-1
        for i in range(limit):
            prodl *= nums[i]
            prodr *= nums[-i-1]
            lp.append(prodl)
            rp.append(prodr)

        rp.reverse()
        for i in range(limit+1):
            rp[i] *= lp[i]

        return rp















