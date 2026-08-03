class Solution:
    def rob(self, nums: List[int]) -> int:
        """
        F(n) -> F(n - 2) or F(n - 3)
        F(n - 1) -> F(n - 3) or F(n - 4)
        """
        iMap = dict()

        def recursive(i):
            if i < 0:
                return 0
            
            if i == 0 or i == 1:
                return nums[i]
            
            curr = nums[i]
            if (i - 2) not in iMap:
                total1 = recursive(i - 2)
                iMap[i - 2] = total1
            else:
                total1 = iMap[i - 2]

            if (i - 3) not in iMap:
                total2 = recursive(i - 3)
                iMap[i - 3] = total2
            else:
                total2 = iMap[i - 3]

            return curr + max(total1, total2)

        return max(recursive(len(nums) - 1), recursive(len(nums) - 2))

