from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def generate_dict(s):
            s_dict={}
            for i in s:
                s_dict[i]=s_dict.get(i,0)+1
            return s_dict
        
        group_anagram=defaultdict(list)
        output=[]
        for i in strs:
            d=generate_dict(i)
            group_anagram[tuple(sorted(d.items()))].append(i)
        
        for key,values in group_anagram.items():
            output.append(values)
        return output