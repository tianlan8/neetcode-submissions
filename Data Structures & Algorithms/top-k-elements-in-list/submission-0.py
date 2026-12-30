class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        f = {}

        for num in nums:
            f[num] = f.get(num, 0) + 1
        
        sorted_f = sorted(f, key=f.get, reverse=True)

        return sorted_f[:k]
        
