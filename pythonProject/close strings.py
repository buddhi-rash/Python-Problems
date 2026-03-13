#time complexity 70ms (98.85%)
#space complexity 17.83mb (11.93%)

class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        list1, list2= [], []

        for i in set(word1):
            list1.append(word1.count(i))
            list2.append(word2.count(i))
        list1.sort()
        list2.sort()

        return True if list1 == list2 else False

#time complexity 198ms (43.42%)
#space complexity 17.4mb (74.64%)

class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if set(word1) != set(word2):
            return False

        def occurence(l):
            hashmap = {}
            for c in l:
                if c in hashmap:
                    hashmap[c] += 1
                else:
                    hashmap[c] = 1
            return sorted(hashmap.values())

        if occurence(word1) == occurence(word2):
            return True

        return False





























































































