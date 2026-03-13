'''Explanation:
Initialization:

n is assigned the length of the string s.
res is initialized as an empty string. This will store the longest palindromic substring found so far.
Helper Function - center:

This function takes three parameters: the string s, and two indices l and r.
It expands outwards from the center (initially l and r), checking for palindromes. It stops when the characters at the current indices l and r are not equal or when the indices go out of bounds.
It returns the substring from l + 1 to r which is the longest palindromic substring centered around l and r.
Main Loop:

The loop iterates through each index i of the string s.
For each index i, it checks two types of palindromes:
Odd-length palindromes: Centered at i (by calling center(s, i, i)).
Even-length palindromes: Centered between i and i + 1 (by calling center(s, i, i + 1)).
For each palindrome found, if its length is greater than the current res, it updates res to this new palindrome.
Return the Result:

After checking all possible centers, the function returns res, which contains the longest palindromic substring.'''


'''Consider the string s = "babad":

For i = 0 (character 'b'):

Checking odd-length palindrome centered at 0: "b".
Checking even-length palindrome centered at 0 and 1: no palindrome.
Longest palindrome so far: "b".
For i = 1 (character 'a'):

Checking odd-length palindrome centered at 1: "aba".
Checking even-length palindrome centered at 1 and 2: no palindrome.
Longest palindrome so far: "aba".
For i = 2 (character 'b'):

Checking odd-length palindrome centered at 2: "bab".
Checking even-length palindrome centered at 2 and 3: no palindrome.
Longest palindrome so far: "bab".
For i = 3 (character 'a'):

Checking odd-length palindrome centered at 3: "a".
Checking even-length palindrome centered at 3 and 4: no palindrome.
Longest palindrome so far: "bab".
For i = 4 (character 'd'):

Checking odd-length palindrome centered at 4: "d".
Checking even-length palindrome centered at 4 and 5: no palindrome.
Longest palindrome so far: "bab".'''

#time complexity O(N) 227ms (92.94%)
#space complexity 16.51mb (70.83%)

class Solution:

    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        def center(s, l, r):
            while l >= 0 and r < n and s[l] == s[r]:
                l -= 1
                r += 1
            return s[l + 1:r]

        res = ""
        for i in range(n):
            odd = center(s, i, i)
            if len(odd) > len(res):
                res = odd
            even = center(s, i, i + 1)
            if len(even) > len(res):
                res = even

        return res


#time complexity O(n^2) 4043ms (21.68%)
#space complexity 16,61mb (41.15%)

class Solution:
    def longestPalindrome(self, s: str) -> str:
        if s == s[::-1]:
            return s

        maxi = 0
        out = s[0]
        i = 2
        n = len(s)
        while i < n:
            for j in range(n-i+1):
                string = s[j:j+i]
                if string == string[::-1] and len(string) > maxi:
                    maxi = max(maxi,len(string))
                    out = string

            i += 1

        return out