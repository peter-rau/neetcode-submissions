class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        cc1 = self.countString(s)
        cc2 = self.countString(t)

        return cc1 == cc2
        


    def countString(self, s):
        cc = dict()
        for c in s:
            if c not in cc:
                cc[c] = 1
            else:
                cc[c] += 1
        return cc