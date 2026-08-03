class Solution:
    def __init__(self):
        self.result = []

    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.dfs([], nums, target)
        return self.result
    


    def dfs(self, indexes, nums, target):
        #print('dfs: {}'.format(indexes))
        total = sum([nums[i] for i in indexes])
        if total > target:
            return
        
        if total == target:
            #print('indexes: {}'.format(indexes))
            self.result.append([nums[i] for i in indexes])
            return

        lastInd = indexes[-1] if indexes else 0

        for i in range(lastInd, len(nums)):
            self.dfs(indexes + [i], nums, target)
