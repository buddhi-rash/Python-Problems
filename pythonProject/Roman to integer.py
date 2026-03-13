#time complexity 43ms (75.45%)
#space complexity 16.48mb (83.79%)

class Solution:
    def romanToInt(self, s: str) -> int:
        hashmap = [
            ("IV",4),
            ("IX",9),
            ("I",1),
            ("V",5),
            ("XL",40),
            ("XC",90),
            ("X",10),
            ("L",50),
            ("CD",400),
            ("CM",900),
            ("C",100),
            ("D",500),
            ("M",1000)

        ]

        integer = 0
        for symbol,value in hashmap:
            while symbol in s:
                integer += value
                s = s[:-len(symbol)]

        return integer



#time complexity 47ms (54.85%)
#space complexity 16.49mb (83.79%)

class Solution:
    def romanToInt(self, s: str) -> int:

        res = 0

        trans = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        for i in range(len(s) - 1):
            if trans[s[i]] < trans[s[i + 1]]:
                res -= trans[s[i]]
            else:
                res += trans[s[i]]
        res += trans[s[-1]]

        return res
