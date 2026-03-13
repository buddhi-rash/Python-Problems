#time complexity 27ms (93.86%)
#space complexity 16.48mb (64.49%)



class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        let = needle[0]
        if needle in haystack:
            i = haystack.index(let)
            index = i
            while haystack[i:i + len(needle)] != needle:
                haystack = haystack[i + 1:]
                i = haystack.index(let)
                index += i + 1

            return index

        return -1

