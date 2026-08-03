class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        """

        F(0) = 0
        F(1) = 0

        F(2) = F(1) = 2 or F(0) = 1 => so F(0) = 1
        F(3) = F(2) = 1 + 1 or F(1) = 2 => so F(2) = 1 + 1 = 2


        """

        accMap = dict()
        accMap[0] = 0
        accMap[1] = 0

        curr = 2
        while curr <= len(cost):
            oneStep = accMap[curr - 1] + cost[curr - 1]
            twoStep = accMap[curr - 2] + cost[curr - 2]
            accMap[curr] = min(oneStep, twoStep)
            curr += 1
        
        return accMap[len(cost)]