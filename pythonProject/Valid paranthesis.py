#time complexity 30ms (87.91%)
#space complexity 16.66mb (13.23%)

class Solution:
    def isValid(self, s: str) -> bool:
        opening = {"(", "{", "["}
        closing = {")": "(", "]": "[", "}": "{"}
        opening_count, closing_count = 0, 0

        paranthesis_stack = []

        for c in s:

            if c in opening:
                paranthesis_stack.append(c)
                opening_count += 1

            if closing_count > opening_count:
                return False

            if c in closing:
                closing_count += 1
                if closing_count <= opening_count and closing[c] != paranthesis_stack.pop():
                    return False

        return False if opening_count != closing_count or paranthesis_stack else True


#time complexity 33ms (74.08%)
#space complexity 16.30mb (98.71%)

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {")": "(", "]": "[", "}": "{"}

        for char in s:
            if char in mapping.values():
                stack.append(char)
            elif char in mapping.keys():
                if stack == [] or mapping[char] != stack.pop():
                    return False

        return stack == []









