class Solution:
    def __init__(self):
        self.result = []

    def subsets(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return []
        
        self.subsetsRecursive([], len(nums))

        actualResult = []
        for l in self.result:
            sub = []
            for i in l:
                sub.append(nums[i])
            actualResult.append(sub)
        
        return actualResult
    
    def subsetsRecursive(self, indexes, size):
        #print('indexes: {}'.format(indexes))
        self.result.append(indexes)

        lastInd = indexes[-1] if len(indexes) else -1
        #print('--> lastInd: {}'.format(lastInd))

        for i in range(lastInd + 1, size):
                self.subsetsRecursive(indexes + [i], size)
