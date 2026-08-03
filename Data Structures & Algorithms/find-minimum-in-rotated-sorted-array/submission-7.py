class Solution:
    def findMin(self, nums: List[int]) -> int:
        startInd = 0
        endInd = len(nums) - 1

        startInd = 0
        endInd = len(nums) - 1
        while startInd < endInd:
            mid = startInd + (endInd - startInd) // 2

            if nums[endInd] < nums[mid]:
                startInd = mid + 1
            else:
                endInd = mid
            
        return nums[startInd]
