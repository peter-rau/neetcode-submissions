class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """

        1   2   8   48
        48  48  24  6

        """
        forward = []
        backward = []
        t = 1
        for n in nums:
            t *= n
            forward.append(t)
        
        t = 1
        nums.reverse()
        for n in nums:
            t *= n
            backward.append(t)
        backward.reverse()

        print('forward: {}'.format(forward))
        print('backward: {}'.format(backward))

        result = []
        for i in range(len(nums)):
            # left
            left = 1
            if i - 1 >= 0:
                left = forward[i - 1]
            
            # right
            right = 1
            if i + 1 < len(nums):
                right = backward[i + 1]
            
            result.append(left * right)
        
        return result
            
            
                

            
        