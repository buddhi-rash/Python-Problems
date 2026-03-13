#time complexity 41ms (85.31%)
#space complexity 16.60mb (42.24%)

class Solution:
    def intToRoman(self, num: int) -> str:
        digits = []
        while num > 0:
            digits.append(num % 10)
            num //= 10

        hashmap = {0: ["I", "V"], 1: ["X", "L"], 2: ["C", "D"], 3: ["M"]}

        Roman = ''
        for i in range(len(digits)):
            digit = digits[i]
            if digit == 5:
                Roman = hashmap[i][1] + Roman
            elif digit == 4:
                Roman = hashmap[i][0] + hashmap[i][1] + Roman
            elif digit == 9:
                Roman = hashmap[i][0] + hashmap[i + 1][0] + Roman
            elif 0 < digit < 4:
                for _ in range(digit):
                    Roman = hashmap[i][0] + Roman
            elif 5 < digit < 9:
                for _ in range(digit - 5):
                    Roman = hashmap[i][0] + Roman
                Roman = hashmap[i][1] + Roman
        return Roman

#time complexity 33ms (98.40%)
#space complexity 16.40mb (97.00%)

class Solution:
    def intToRoman(self, num: int) -> str:
        # Define mappings for Roman numerals
        roman_numerals = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I")
        ]

        roman = ""

        for value, symbol in roman_numerals:
            while num >= value:
                roman += symbol
                num -= value

        return roman






