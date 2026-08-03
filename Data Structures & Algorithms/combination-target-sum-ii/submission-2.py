class Solution:

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates.sort()

        def dfs(items, startInd, candidates, target, total):
            if total == target:
                #print('total == target: {}'.format(total, target))
                result.append([candidates[i] for i in items])
                return
            elif total < target and startInd < len(candidates):
                #print('valueList: {} keep counting'.format(valueList))
                checked = set()
                for ind in range(startInd, len(candidates)):
                    val = candidates[ind]
                    
                    if val not in checked:
                        items.append(ind)
                        dfs(items, ind + 1, candidates, target, total + val)
                        items.pop()
                        #print('-->newItems: {}, nextInd: {}'.format(newItems, ind + 1))
                    checked.add(val)
        
        dfs([], 0, candidates, target, 0)


        return result