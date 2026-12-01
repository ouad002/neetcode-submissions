class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_c=Counter(nums)
        rank=sorted(nums_c, key=nums_c.get, reverse=True)
        return rank[:k]
        