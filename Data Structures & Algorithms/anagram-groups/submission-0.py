class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sMap = dict()
        for s in strs:
            sStr = self.sortStr(s)
            if sStr in sMap:
                sMap[sStr].append(s)
            else:
                sMap[sStr] = [s]
        
        result = []
        for _, v in sMap.items():
            result.append(v)
        
        return result

    def sortStr(self, s):
        cs = [c for c in s]
        cs.sort()
        return "".join(cs)

    
    