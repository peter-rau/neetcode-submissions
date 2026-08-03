class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums:
            return -1
        
        start = 0
        end = len(nums) - 1

        while start <= end:
            #print('start: {}, end: {}'.format(start, end))
            mid = start + ((end - start) // 2)
            #print('mid: {}'.format(mid))

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                start = mid + 1
            else:
                end = mid - 1
            
        return -1