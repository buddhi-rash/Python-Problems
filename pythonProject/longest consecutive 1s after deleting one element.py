#time complexity 446ms (69.24%)
#space complexity 19.12mb (99.35%)
#sliding window approach

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left = 0
        maxl = 0
        pops = 1
        for i in range(len(nums)):
            if nums[i] == 0:
                pops -= 1

            while pops < 0:
                if nums[left] == 0:
                    pops += 1

                left += 1

            maxl = max(maxl, i - left)

        return maxl


#time complexity 423ms (87.64%)
#space complexity 19.55mb (62.07%)
#sliding window approach

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        k = 1
        left = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                k -= 1
            if k < 0:
                if nums[left] == 0:
                    k += 1
                left += 1
        return i - left

#time complexity 450ms (65.32%)
#space complexity 19.50mb (85.84%)
#sliding window approach

class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left = 0
        maxl = 0
        pops = 1
        for i in range(len(nums)):
            if nums[i] == 0:
                pops -= 1

            if pops < 0:
                if nums[left] == 0:
                    pops += 1
                left += 1

            maxl = max(maxl, i - left)

        return maxl































































































