class Solution:
    def countBits(self, n: int) -> List[int]:
        """
        0 1 1 2   0 ~ 3
        1 2 2 3   4 ~ 7

                  8 ~ 16
                  1000, 1001, 1010, 1011, 1100, 
        


        """
        counts = []
        for i in range(0, n + 1):
            count = 0
            v = i
            while v > 0:
                r = v % 2
                v = v // 2
                if r > 0:
                    count += 1
            counts.append(count)
        return counts