class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        # find min
        startInd = 0
        endInd = len(nums) - 1
        while startInd < endInd:
            mid = startInd + (endInd - startInd) // 2
            if nums[endInd] < nums[mid]:
                startInd = mid + 1
            else:
                endInd = mid
        minInd = startInd
        print('minInd: {}'.format(minInd))

        # search from min
        def getRealInd(ind):
            newInd = ind + minInd
            return newInd % len(nums)
        
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2
            if nums[getRealInd(mid)] == target:
                return getRealInd(mid)
            elif nums[getRealInd(mid)] > target:
                right = mid - 1
            else:
                left = mid + 1
        
        return -1

