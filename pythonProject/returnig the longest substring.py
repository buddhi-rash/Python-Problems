'''Algorithm Explanation
Initialization:

char_map: A dictionary to store the last seen index of each character.
max_length: An integer to store the length of the longest substring found so far.
left: An integer representing the left boundary of the current window.
Iterate Over the String:

We use a loop to iterate over each character in the string using the right pointer, which represents the right boundary of the current window.
Check for Repeating Characters:

For each character s[right], check if it is already in the char_map.
If it is, update the left pointer to char_map[s[right]] + 1 if char_map[s[right]] + 1 is greater than the current value of left. This moves the left pointer to the right of the last occurrence of s[right] to ensure the substring between left and right is unique.
Update Character Index:

Update char_map with the current index of s[right] to mark the latest position of this character.
Calculate and Update Maximum Length:

Calculate the length of the current window, which is right - left + 1.
If this length is greater than max_length, update max_length.'''


#Time and space complexity O(N)

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == '':
            return 0

        charmap = {}
        l = 0
        n = len(s)
        length = 0

        for r in range(n):
            if s[r] in charmap:
                l = max(l, charmap[s[r]] + 1)

            charmap[s[r]] = r

            length = max(length, r - l + 1)

        return length


#time complexity O(N^3)

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == '':
            return 0

        maxi = 1

        i = 2
        while i <= len(s) + 1:
            for j in range(len(s) - i + 1):
                substring = s[j:j + i]
                capable = True
                for ch in substring:
                    if substring.count(ch) > 1:
                        capable = False
                if capable:
                    maxi = max(maxi, i)

            i += 1
        return maxi


