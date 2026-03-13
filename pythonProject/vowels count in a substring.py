#time complexity 75ms (98.08%)
#space complexity 17.25mb (46.12%)
#sliding window approach
class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = {'a', 'e', 'i', 'o', 'u'}
        vowel_count = 0
        for i in range(k):
            if s[i] in vowels:
                vowel_count += 1

        max_vowels = vowel_count
        for j in range(k, len(s)):
            if s[j] in vowels:
                vowel_count += 1
            if s[j - k] in vowels:
                vowel_count -= 1
            if vowel_count > max_vowels:
                max_vowels = vowel_count

        return max_vowels



























































