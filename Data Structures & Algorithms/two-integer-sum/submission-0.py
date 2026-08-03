class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        if not nums or len(nums) <= 1:
            return None
        check = dict()
        for i, n in enumerate(nums):
            if n in check:
                return [check[n], i]

            aim = target - n
            check[aim] = i

        return None