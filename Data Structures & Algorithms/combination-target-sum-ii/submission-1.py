class Solution:

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates.sort()

        def dfs(items, startInd, candidates, target):
            valueList = [candidates[i] for i in items]
            total = sum(valueList)
            if total == target:
                #print('total == target: {}'.format(total, target))
                result.append(valueList)
                return
            elif total < target and startInd < len(candidates):
                #print('valueList: {} keep counting'.format(valueList))
                checked = set()
                for ind in range(startInd, len(candidates)):
                    val = candidates[ind]
                    
                    if val not in checked:
                        newItems = items.copy()
                        newItems.append(ind)
                        dfs(newItems, ind + 1, candidates, target)
                        #print('-->newItems: {}, nextInd: {}'.format(newItems, ind + 1))
                    checked.add(val)
        
        dfs([], 0, candidates, target)


        return result