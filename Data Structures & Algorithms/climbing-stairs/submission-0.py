class Solution:
    def climbStairs(self, n: int) -> int:
        """

        F(5) = F(4) + F(3)
        
        F(4) = F(3) + F(2)

        F(3) = F(2) + F(1)

        F(2) = 2

        F(1) = 1

        """
        fMap = dict()
        fMap[0] = 0
        fMap[1] = 1
        fMap[2] = 2

        if n in fMap:
            return fMap[n]
        
        curr = 3
        while curr <= n:
            fMap[curr] = fMap[curr - 1] + fMap[curr - 2]
            curr += 1
        
        return fMap[n]
