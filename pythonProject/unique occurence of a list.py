#time complexity 39ms (73.53%)
#space complexity 16.61mb (55.12%)
#using a hashmap

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        hashmap = {}
        for n in arr:
            if n in hashmap:
                hashmap[n] += 1
            else:
                hashmap[n] = 1

        occurence = list(hashmap.values())
        if len(occurence) != len(set(occurence)):
            return False
        return True


#time complexity 34ms (93.10%)
#space complexity 16.55mb (90.08%)
#using from imorting counter from collector library

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        from collections import Counter
        count = Counter(arr)
        occurrences = list(count.values())
        return len(occurrences) == len(set(occurrences))

























































































