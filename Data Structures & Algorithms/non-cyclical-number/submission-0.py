class Solution:
    def isHappy(self, n: int) -> bool:
        unique = set()
        def squareOfDigits(n):
            total = 0
            v = n
            while v > 0:
                remain = v % 10
                total += remain * remain
                v = v // 10
            return total
        while n not in unique:
            unique.add(n)
            n = squareOfDigits(n)
            if n == 1:
                return True
        return False
