#Time Complexity 39ms(81%)
#Space Complexity 16.45(87.56%)

class Solution:
    def countAndSay(self, n: int) -> str:
        def compress(num):
            return_num = ""
            current = num[0]
            count = 0
            for digit in num:
                if digit == current:
                    count += 1
                else:
                    return_num += str(count) + (current)
                    current = digit
                    count = 1
            return_num += str(count) + (current)
            return (return_num)

        num = "1"
        for i in range(n - 1):
            num = compress(num)
        return num
