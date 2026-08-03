class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []

        result = [None] * len(temperatures)
        for i, t in enumerate(temperatures):
            #print('------------')
            #print('stack: {}'.format(stack))
            if stack:
                while stack and temperatures[stack[-1]] < t:
                    #print('pop')
                    prevInd = stack.pop()
                    result[prevInd] = i - prevInd
            
            stack.append(i)

        for i, r in enumerate(result):
            if r == None:
                result[i] = 0
        
        return result



