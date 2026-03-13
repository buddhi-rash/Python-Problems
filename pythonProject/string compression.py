#time complexity 56ms (70.44%)
#space complexity 16.57mb (91.19%)

class Solution:
    def compress(self, chars: list[str]) -> int:
        ind = 0
        current = chars[0]
        count = 1
        for i in range(1,len(chars)):
            if chars[i] == current:
                count += 1
            else:
                chars[ind] = current
                ind += 1
                if count > 1:
                    for c in str(count):
                        chars[ind] = c
                        ind += 1
                current = chars[i]
                count = 1

        if current == chars[-1]:
            chars[ind] = current
            ind += 1
            if count > 1:
                for c in str(count):
                    chars[ind] = c
                    ind += 1
        return ind


















































