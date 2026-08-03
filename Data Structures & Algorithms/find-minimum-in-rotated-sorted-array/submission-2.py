class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        [3, 3, 4, 5, 6, 1, 2]


        [6, 1, 2, 3, 3, 4, 5]

        [4, 5, 6, 1, 2, 3, 3]

        [5, 6, 1, 2, 3, 3, 4]
        """
        startInd = 0
        endInd = len(nums) - 1

        pivot = -1
        a = 10
        while startInd <= endInd:
            print('s: {}, e: {}'.format(startInd, endInd))
            pivot = startInd + (endInd - startInd) // 2

            if endInd - startInd <= 1:
                return min(nums[endInd], nums[startInd])
            if nums[pivot] <= nums[endInd]:
                endInd = pivot
            elif nums[startInd] <= nums[pivot]:
                startInd = pivot
            

        
        return None
