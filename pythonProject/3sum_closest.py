#time complexity 350ms (83.37%)
#space complexity 16.69mb (33.29%)


class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        diff = abs(nums[0]+nums[1]+nums[2] - target)
        return_summ = nums[0]+nums[1]+nums[2]
        i = 0
        n = len(nums)
        while i < n-2:
            left = i+1
            right = n-1
            while left < right:
                summ = nums[i] + nums[left] + nums[right]
                if summ == target:
                    return target
                elif abs(summ - target) < diff:
                    diff = abs(summ - target)
                    return_summ = summ
                elif summ < target:
                    left += 1
                else:
                    right -= 1
            i += 1
        return return_summ