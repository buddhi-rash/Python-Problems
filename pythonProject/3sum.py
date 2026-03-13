#time complexity 891ms (31.07%)
#space complexity 20.66mb (63.74%)

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        triplet = []
        nums.sort()
        i = 0
        n = len(nums)

        while i < n - 2:
            j = i + 1
            k = n - 1

            while j < k:
                summ = nums[i] + nums[j] + nums[k]

                if summ <= 0:
                    if summ == 0:
                        triplet.append([nums[i], nums[j], nums[k]])

                    while nums[j + 1] == nums[j] and j < k - 1:
                        j += 1
                    j += 1

                else:
                    while nums[k - 1] == nums[k] and j < k - 1:
                        k -= 1
                    k -= 1

            while nums[i + 1] == nums[i] and i < k - 1:
                i += 1
            i += 1

        return triplet







