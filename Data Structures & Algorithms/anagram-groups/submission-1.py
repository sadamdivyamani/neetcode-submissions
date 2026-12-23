from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_dict=defaultdict()
        for s in strs:
            key=tuple(sorted(s))
            if key in anagram_dict.keys():
                anagram_dict[key].append(s)
            else:
                anagram_dict[key]=[s]
        return list(anagram_dict.values())
        