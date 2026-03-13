#time complexity 138ms (28.05%)
#space complexity 18.02mb (58.93%)

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left, right = 0, len(nums) - 1

        while left < right:
            if nums[left] == 0:
                nums.append(nums.pop(left))
                right -= 1

            else:
                left += 1

#time complexity 123ms (72.97%)
#space complexity 18.06mb (58.93%)


class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # Two-pointer approach
        # `last_non_zero_found_at` is the index of the last non-zero element found
        last_non_zero_found_at = 0

        # Move all non-zero elements to the beginning of the list
        for current in range(len(nums)):
            if nums[current] != 0:
                nums[last_non_zero_found_at] = nums[current]
                last_non_zero_found_at += 1

        # Fill the remaining positions with zeros
        for i in range(last_non_zero_found_at, len(nums)):
            nums[i] = 0
































