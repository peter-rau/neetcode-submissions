import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        ts = s.lower()
        ns = ""
        for c in ts:
            if (ord(c) >= ord('a') and ord(c) <= ord('z')) or (ord(c) >= ord('0') and ord(c) <= ord('9')):
                ns += c

        print(ns)
        left = 0
        right = len(ns) - 1
        while left < right:
            if ns[left] != ns[right]:
                return False
            left += 1
            right -= 1
        
        return True