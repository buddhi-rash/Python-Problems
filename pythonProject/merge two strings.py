#time complexity 28ms (92.19%)
#space complexity 16.51mb (34.97%)

class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        out = ''
        n1, n2 = len(word1), len(word2)

        if n1 <= n2:
            for i in range(n1):
                out += word1[i] + word2[i]
            out += word2[i + 1:]
            return out
        for i in range(n2):
            out += word1[i] + word2[i]
        out += word1[i + 1:]
        return out




