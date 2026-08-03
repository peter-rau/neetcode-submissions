class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def toResult(indexes):
            print('toResult: {}'.format(indexes))
            r = []
            sInd = 0
            ii = 0
            while ii < len(indexes):
                if s[sInd:indexes[ii]]:
                    print('----> append 1: {}'.format(s[sInd:indexes[ii]]))
                    r.append(s[sInd:indexes[ii]])
                sInd = indexes[ii]
                ii += 1
            if sInd < len(s):
                print('----> append 2: {}, ind: {}, s: {}'.format(s[sInd], sInd, s))
                r.append(s[sInd:])
            return r

        def isPalindrome(s):
            left = 0
            right = len(s) - 1
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        result = []

        def dfs(cutIndexes):
            print('cutIndexes: {}'.format(cutIndexes))
            if len(cutIndexes) > len(s):
                return
            
            sInd = 0
            for ci in cutIndexes:
                print('--> cut index: {}'.format(ci))
                ss = s[sInd:ci]
                if not ss:
                    continue
                if not isPalindrome(ss):
                    print('--> not palindrome: ss: {}, f:{}. e: {}'.format(ss, sInd, ci))
                    return
                sInd = ci
            
            print('isLastPalindrome: {}'.format(s[cutIndexes[-1]:len(s)]))
            if isPalindrome(s[cutIndexes[-1]:len(s)]):
                result.append(toResult(cutIndexes))
            
            for ci in range(cutIndexes[-1] + 1, len(s)):
                cutIndexes.append(ci)
                dfs(cutIndexes)
                cutIndexes.pop()

        
        dfs([0])

        return result