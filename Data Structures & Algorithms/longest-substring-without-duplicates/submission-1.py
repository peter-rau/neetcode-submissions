class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        zxyzxyz

        z:0
        x:1
        y:2

        zxy x 


        """
        if not s:
            return 0
        
        longestLength = 0

        left = 0
        right = 0
        
        uniqueMap = dict()
        while right < len(s):
            print('left: {}, right: {}'.format(left, right))
            currChar = s[right]

            if currChar in uniqueMap and uniqueMap[currChar] >= left:
                left = uniqueMap[currChar] + 1
                print('new left: {}'.format(left))

            uniqueMap[currChar] = right
            print('uniqueMap: {}'.format(uniqueMap))

            currLength = right - left + 1
            print('currLength: {} = {} - {} + 1'.format(currLength, right, left))
            if currLength > longestLength:
                longestLength = currLength

            right += 1
        
        return longestLength


       