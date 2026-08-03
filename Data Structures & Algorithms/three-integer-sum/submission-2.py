class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        unique = set()
        results = self.pickNum(nums, [])
        final = []
        for r in results:
            ns = [nums[i] for i in r]
            ns.sort()
            s = "{}".format(ns)
            if s in unique:
                continue
            unique.add(s)
            final.append(ns)
        
        return final

    
    def pickNum(self, nums, picked):
        if len(picked) == 3:
            return [picked] if sum([nums[i] for i in picked]) == 0 else None
        
        noPickInd = set(picked)
        results = []
        for i, n in enumerate(nums):
            if i in noPickInd:
                continue
            r = self.pickNum(nums, picked + [i])
            if r:
                results = results + r
        
        return results

        
            