#time complexity 48ms (67.63%)
#space complexity 18.07mb (15.67%)

class Solution:
    def reverseVowels(self, s: str) -> str:
        vow_ind = []
        vows = ['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']

        for i in range(len(s)):
            if s[i] in vows:
                vow_ind.append(i)

        List = list(s)
        for j in range(len(vow_ind) // 2):
            List[vow_ind[j]], List[vow_ind[-j - 1]] = List[vow_ind[-j - 1]], List[vow_ind[j]]

        return ''.join(List)


#time complexity 43ms (86.07%)
#space complexity 17.46mb (67.00%)

class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set('aeiouAEIOU')
        s_list = list(s)  # Convert string to list to allow modification
        left, right = 0, len(s) - 1

        while left < right:
            if s_list[left] not in vowels:
                left += 1
            elif s_list[right] not in vowels:
                right -= 1
            else:
                s_list[left], s_list[right] = s_list[right], s_list[left]
                left += 1
                right -= 1

        return ''.join(s_list)


















