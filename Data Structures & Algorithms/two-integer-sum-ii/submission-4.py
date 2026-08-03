class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            print('[{}, {}]'.format(left, right))
            if numbers[left] + numbers[right] == target:
                return [left + 1, right + 1]

            nextDistLeft = abs(target - (numbers[left + 1] + numbers[right]))
            nextDistRight = abs(target - (numbers[left] + numbers[right - 1]))

            if nextDistLeft < nextDistRight:
                left += 1
            else:
                right -= 1

        
        return []