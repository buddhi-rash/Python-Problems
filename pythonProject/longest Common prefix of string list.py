#time complexity 33ms (84.53%)
#space complexity 16.65mb (24.57%)

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        common_prefix = ""
        left = 0
        while left < len(min(strs)):
            prefix = strs[0][left]
            for words in strs:
                if words[left] != prefix:
                    return common_prefix
            common_prefix += prefix
            left += 1
        return common_prefix

#time complexity 43ms (23.03%)
#space complexity 16.50mb (94.87%)


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if not strs:
            return ""

        min_length = min(len(s) for s in strs)

        common_prefix = ""

        # Iterate over the characters up to the length of the shortest string
        for i in range(min_length):
            # Check if all characters at index i are the same
            first_char = strs[0][i]
            if all(s[i] == first_char for s in strs):
                common_prefix += first_char
            else:
                break

        return common_prefix