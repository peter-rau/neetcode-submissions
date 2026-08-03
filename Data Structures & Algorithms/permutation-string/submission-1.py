class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        sSize = len(s1)
        s1Hash = self.hashing(s1)
        for i in range(0, len(s2) - len(s1) + 1):
            temp = s2[i:i+sSize]
            tempHash = self.hashing(temp)

            if s1Hash == tempHash:
                return True
        
        return False
    
    def hashing(self, s):
        r = dict()
        for c in s:
            if c not in r:
                r[c] = 1
            else:
                r[c] += 1
        return r

