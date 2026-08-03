class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        """
        1 to max(piles)

        Ex2.

        1 to 25

        (25 - 1) / 2 = 12

        """
        maxBanana = 0
        for p in piles:
            maxBanana += p

        start = 1
        end = maxBanana

        print('maxBanana: {}, start: {}, end: {}'.format(maxBanana, start, end))

        mid = -1

        lastWorkingHrs = 0
        while start <= end:
            mid = start + ((end - start) // 2)
            print('start: {}, end: {}, mid = {}'.format(start, end, mid))
            
            hrs = 0
            for p in piles:
                hrs += p // mid
                if p % mid > 0:
                    hrs += 1
            print('--> hrs: {}'.format(hrs))
            if hrs > h:
                if mid + 1 <= maxBanana:
                    start = mid + 1
                else:
                    return mid
            else:
                lastWorkingHrs = mid
                if mid - 1 >= 1:
                    end = mid - 1
                else:
                    return mid        

        return lastWorkingHrs