#time complexity 825ms (99.06%)
#space complexity 28.35mb (51.11%)
#sliding window approach

import statistics


class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        if len(nums) <= k:
            return statistics.mean(nums)
        
        allsum = sum(nums[:k])
        maxsum = allsum

        if k == 1:
            return max(nums)

        left = 0
        for i in range(k, len(nums)):
            allsum += nums[i] - nums[left]
            if allsum > maxsum:
                maxsum = allsum

            left += 1

        return maxsum / k

#We can use left as (i-k)

    """for i in range(k, len(nums)):
        allsum += nums[i] - nums[left]
        if allsum > maxsum:
            maxsum = allsum"""

























































