from collections import deque
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        queue = deque()

        return list(self.find(queue, n - 1, n, "("))
        
    
    def find(self, ps, oc, cc, p):
        #print('---- PS: {}, oc: {}, cc: {}, P: {}'.format(ps, oc, cc, p))
        if not ps:
            print('not PS')
            ps.append(p)
        else:
            #print('PS')
            for i in range(len(ps)):
                s = ps.popleft()
                s += p
                ps.append(s)
        
        result1 = deque()
        result2 = deque()

        if oc == 0 and cc == 0:
            return ps

        #print('--> after PS: {}'.format(ps))
        if oc > 0:
            result1 = self.find(ps.copy(), oc - 1, cc, "(")

        if oc < cc and cc > 0:
            result2 = self.find(ps.copy(), oc, cc - 1, ")")
        
        result1.extend(result2)
        return result1


                
