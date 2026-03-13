#time complexity 400ms (91.25%)
#space complexity 16.90mb (96.41%)
#sliding window approach

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        swaps = 0
        maxl = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                swaps += 1

            if swaps >= k:
                if swaps == k:
                    maxl = max(maxl, i - left + 1)
                else:
                    left += 1
                    if nums[left - 1] == 0:
                        swaps -= 1

        if maxl == 0 and k > swaps:
            return len(nums)
        return maxl


#time complexity 432ms (91.25%)
#space complexity 16.90mb (96.41%)
#sliding window approach

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        maxlen = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                k -= 1

            while k < 0:
                if nums[left] == 0:
                    k += 1
                left += 1

            if (i - left + 1) > maxlen:
                maxlen = (i - left + 1)

        return maxlen


































































