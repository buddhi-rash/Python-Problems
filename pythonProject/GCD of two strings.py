#time complexity 44ms (17.79%)
#space complexity 16.62mb (18.68%)

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        n1, n2 = len(str1), len(str2)
        i, j = 0, 0
        out = ''
        while i < n1 and j < n2 and str1[i] == str2[j]:
            if n1 % (i + 1) == 0 and n2 % (i + 1) == 0:
                count1 = n1 // (i + 1)
                count2 = n2 // (i + 1)
                string = str1[:i + 1]
                if count1 * string == str1 and count2 * string == str2:
                    out = string

            i, j = i + 1, j + 1

        return out


#time complexity 39ms (41.65%)
#space complexity 16.54mb (50.48%)

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ''

        n1, n2 = len(str1), len(str2)

        def gcd(x, y):
            if x > y:
                d = gcd(x - y, y)
            elif y > x:
                d = gcd(x, y - x)
            else:
                d = x
            return d

        l = gcd(n1, n2)

        return str1[:l]

















