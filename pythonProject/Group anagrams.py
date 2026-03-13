#time complexity 86ms (74.22%)
#space complexity 20.67mb (38.96%)


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        anagram_map = {}

        for word in strs:
            s = tuple(sorted(word))

            if s in anagram_map:
                anagram_map[s].append(word)
            else:
                anagram_map[s] = [word]

        return anagram_map.values()


