# Time Complexity 56ms (76.97%)
#space complexity 17.78mb (31.75%)

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        valuemap = {}
        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in valuemap:
                return [i,valuemap[needed]]

            else:
                valuemap[nums[i]] = i

#time complexity 484ms (38.24%)
#space complexity 17.39mb (76.42%)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        valuemap = {}
        for i in range(len(nums)):
            needed = target - nums[i]
            if needed in valuemap:
                return [i, valuemap[needed]]

            else:
                valuemap[nums[i]] = i


