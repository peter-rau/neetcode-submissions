class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        v = n
        while v > 0:
            r = v % 2
            v = v // 2
            if r > 0:
                count += 1
        return count
        