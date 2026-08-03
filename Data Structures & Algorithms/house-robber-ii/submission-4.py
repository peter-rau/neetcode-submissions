class Solution:
    def rob(self, nums: List[int]) -> int:

        def subRob(nums):
            print('nums: {}'.format(nums))
            n = len(nums)
            if n == 0: return 0
            if n == 1: return nums[0]
            if n == 2: return max(nums[0], nums[1])

            dp = [0] * n
            dp[0] = nums[0]
            dp[1] = nums[1]
            dp[2] = nums[0] + nums[2]

            for i in range(3, n):
                dp[i] = nums[i] + max(dp[i - 2], dp[i - 3])
            return max(dp[-1], dp[-2])

        if len(nums) == 1:
            return nums[0]
        
        print('left: {}'.format(subRob(nums[:-1])))
        print('right: {}'.format(subRob(nums[1:])))
        return max(subRob(nums[:-1]), subRob(nums[1:]))