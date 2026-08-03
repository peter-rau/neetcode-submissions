class Solution:
    def search(self, nums: List[int], target: int) -> int:

        startInd = 0
        endInd = len(nums) - 1
        pivot = None
        
        while startInd <= endInd:
            pivot = (endInd - startInd) // 2 + startInd

            if target == nums[pivot]:
                return pivot
            elif target > nums[pivot]:
                startInd = pivot + 1
            else:
                endInd = pivot - 1


        return -1

