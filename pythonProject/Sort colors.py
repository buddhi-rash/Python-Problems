#time complexity 40ms (36.63%)
#space complexity 16.55mb (21.33%)

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        executions,i = 0,0
        while executions < len(nums):
            if nums[i] == 0:
                nums.pop(i)
                nums.insert(0,0)
                i += 1
            elif nums[i] == 2:
                nums.pop(i)
                nums.append(2)
            else:
                i += 1
            executions += 1
            print(nums,i)

#time complexity 40ms (36.63%)
#space complexity 16.55mb (21.33%)

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        left, mid, right, = 0, 0, len(nums) - 1

        while mid <= right:

            if nums[mid] == 0:
                nums[left], nums[mid] = nums[mid], nums[left]

                mid += 1
                left += 1

            elif nums[mid] == 1:
                mid += 1

            else:
                nums[mid], nums[right] = nums[right], nums[mid]
                right -= 1