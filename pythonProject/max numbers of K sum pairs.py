#time complexity 477ms (90.21%)
#space complexity 28.77mb (63.35%)

class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        hashmap = {}
        count = 0
        for i in range(len(nums)):
            if nums[i] > k:
                continue

            remaining = k - nums[i]

            if remaining in hashmap and hashmap[remaining] > 0:
                hashmap[remaining] -= 1
                count += 1

            elif nums[i] in hashmap:
                hashmap[nums[i]] += 1

            else:
                hashmap[nums[i]] = 1

        return count
























































