#time complexity 124ms (14.48%)
#space complexity 18.4mb (9.56%)


class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        already_seen = set()
        i = 0
        while i < len(nums):
            if nums[i] in already_seen:
                nums.pop(i)
            else:
                already_seen.add(nums[i])
                i += 1
        return len(already_seen)



#time complexity 76ms (55.57%)
#space complexity 17.97mb (38.01%)



class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        if not nums:
            return 0

        j = 1  # Pointer for placing unique elements

        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                nums[j] = nums[i]
                j += 1

        return j

