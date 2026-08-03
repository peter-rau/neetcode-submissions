class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()

        result = []
        for i, n in enumerate(nums):
            prev = None
            if i - 1 >= 0:
                prev = nums[i - 1]

            if prev == None:
                result.append(1)
            else:
                if n - prev == 1:
                    result.append(result[i - 1] + 1)
                elif n - prev == 0:
                    result.append(result[i - 1])
                else:
                    result.append(1)
        longest = 0
        for r in result:
            if r > longest:
                longest = r

        return longest  
            
        """

        2 20 4 10 3 5


        """
            

        

