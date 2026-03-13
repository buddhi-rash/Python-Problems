#time complexity 46ms (82.14%)
#space complexity 31.39mb (36.15%)
#ZigZag traversal of a string


class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s
        if numRows == 2:
            converted = ''
            for i in range(0,len(s),2):
                converted += s[i]
            for j in range(1,len(s),2):
                converted += s[j]
            return converted

        D_list = [[] for _ in range(numRows)]
        k = 0
        for c in s:
            if k > -1:
                D_list[k].append(c)
                k += 1
            if k == numRows:
                k = - 2
                continue
            if k < 0:
                D_list[k].append(c)
                k -= 1
            if k + numRows == 0:
                k = 0

        converted = ''
        for row in D_list:
            converted += ''.join(row)
        return converted


#time complexity 53ms (51.12%)
#space complexity 15.56mb (83.17%)
#ZigZag traversal of a string more simplified defined approach

class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows == 1:
            return s

        rows = [''] * numRows
        index = 0
        step = 1

        for char in s:
            rows[index] += char

            if index == 0:
                step = 1
            elif index == numRows - 1:
                step = -1

            index += step

        return ''.join(rows)

