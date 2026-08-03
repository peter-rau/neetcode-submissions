class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # find max rate
        maxRate = 0
        for p in piles:
            maxRate = p if p > maxRate else maxRate
        
        startRate = 1
        endRate = maxRate

        maxHrs = 0
        pivot = maxRate
        while startRate <= endRate:
            newPivot = startRate + (endRate - startRate) // 2

            maxHrs = sum([math.ceil(p / newPivot) for p in piles])

            
            print('pivot: {}, newPivot: {}, maxHrs: {}, s: {}, e: {}'.format(pivot, newPivot, maxHrs, startRate, endRate))

            if maxHrs <= h:
                pivot = min(pivot, newPivot)
                endRate = newPivot - 1
            else:
                startRate = newPivot + 1
        
        return pivot

