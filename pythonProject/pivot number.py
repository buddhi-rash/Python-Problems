#time complexity 127ms (39.85%)
#space complexity 17.59mb (97.48%)

class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        ls, rs = 0, sum(nums)
        for i in range(len(nums)):
            rs -= nums[i]
            if ls == rs:
                return (i)
            ls += nums[i]

        return -1






























































































