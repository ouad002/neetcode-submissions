class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_c={}
        for num in nums:
            nums_c[num]=1+nums_c.get(num,0)
        rank=sorted(nums_c, key=nums_c.get, reverse=True)
        return rank[:k]
        