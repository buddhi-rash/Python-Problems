#time complexity 41ms (17.55%)
#space complexity 16.36mb (94.43%)
#using a nested loops direct approach

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if digits == "":
            return []
        keyboard = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        output = [""]

        for num in digits:
            temporary = []
            for word in output:
                for char in keyboard[num]:
                    temporary.append(word + char)
            output = temporary
        return output


#time complexity 32ms (77.01%)
#space complexity 16.64mb (6.83%)
#using a recurrsive approach

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []

        digit_to_letters = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz',
        }

        def backtrack(idx, comb):
            if idx == len(digits):
                res.append(comb[:])
                return

            for letter in digit_to_letters[digits[idx]]:
                backtrack(idx + 1, comb + letter)

        res = []
        backtrack(0, "")

        return res














