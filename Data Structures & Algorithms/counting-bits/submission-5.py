class Solution:
    def countBits(self, n: int) -> List[int]:
        """
        0 1         0 ~ 1
        1 2         2 ~ 3
        1 2 2 3     4 ~ 7

                  8 ~ 16
                  1000, 1001, 1010, 1011, 1100, 1101, 1110, 1111
        
        1 2 2 3 2 3 3 4

        """
        if n == 0:
            return [0]
        if n == 1:
            return [0, 1]
        border = 2
        dp = [-1] * (n + 1)
        dp[0] = 0
        dp[1] = 1

        for i in range(2, n + 1):
            if i == border * 2:
                border = border * 2
            print('--> i: {}, border: {}, res: {}'.format(i, border, i ^ border))
            v = dp[i ^ border] + 1
            dp[i] = v
        
        return dp
            
        