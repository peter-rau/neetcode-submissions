class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """




        [1,7,2,5,4,7,3,6]

        [0,]
        """
        maxWaterOfStartHeight = []
        for i, h in enumerate(heights):
            #print('----------')
            for j, w in enumerate(maxWaterOfStartHeight):
                area = (i - j) * min([heights[j], h])
                #print('area {} to {} = {}'.format(j, i, area))
                if maxWaterOfStartHeight[j] < area:
                    maxWaterOfStartHeight[j] = area
                
            maxWaterOfStartHeight.append(0)
        
        return max(maxWaterOfStartHeight)

