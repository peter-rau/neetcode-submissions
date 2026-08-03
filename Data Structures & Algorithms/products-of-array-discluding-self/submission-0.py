class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """

        1   2   8   48
        48  48  24  6

        """
        result = []
        for i, n in enumerate(nums):
            v = 1
            for j, m in enumerate(nums):
                if i == j:
                    continue
                else:
                    v *= m
            result.append(v)
        return result
                

            
        