class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        result = []


        def dfs(items, selectedIndex):
            if len(nums) ==len(items):
                result.append(items.copy())
                return
            
            for i in range(len(nums)):
                if i not in selectedIndex:
                    items.append(i)
                    selectedIndex.add(i)
                    dfs(items, selectedIndex)
                    items.pop()
                    selectedIndex.remove(i)
        
        dfs([], set())

        return [[nums[i] for i in r] for r in result]
