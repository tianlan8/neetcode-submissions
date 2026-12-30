class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_strs = {}
        
        for s in strs:
            sorted_s = "".join(sorted(s))

            if sorted_s not in sorted_strs:
                sorted_strs[sorted_s] = []
            sorted_strs[sorted_s].append(s)

        return list(sorted_strs.values())

