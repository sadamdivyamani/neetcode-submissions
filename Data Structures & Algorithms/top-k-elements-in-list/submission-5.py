from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_dict=Counter(nums)
        sorted_dict=dict(sorted(count_dict.items(),key=lambda item: item[1], reverse=True))
        return list(sorted_dict.keys())[:k]
        