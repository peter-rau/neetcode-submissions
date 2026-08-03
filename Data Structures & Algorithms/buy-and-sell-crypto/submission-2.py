class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxEarning = 0
        minBuyInd = None
        for i, p in enumerate(prices):
            if minBuyInd == None or p < prices[minBuyInd]:
                minBuyInd = i
            
            earning = p - prices[minBuyInd]
            if earning > maxEarning:
                maxEarning = earning
        
        return maxEarning
        

            

            

