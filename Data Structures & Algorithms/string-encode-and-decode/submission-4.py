class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return "___"

        final = ""
        newStrs = []
        for s in strs:
            if "_" in s:
                print('ENCODE Found _')
                s = s.replace("_", "__")
                print('E: {}'.format(s))
            newStrs.append(s)
        
        print('--> newStrs: {}'.format(newStrs))
        final =  "_".join(newStrs)
            
        print("encode: {}".format(final))
        return final

    def decode(self, s: str) -> List[str]:
        print('decode: {}'.format(s))
        if s == "___":
            return []

        result = []
        temp = ""
        flag = False
        for i, c in enumerate(s):
            print('--> i: {}, c: {}'.format(i, c))
            if flag:
                flag = False
                continue

            if c == "_":
                print('Found _: {}'.format(i, s[i+1]))
                if i + 1 < len(s) and s[i + 1] == "_":
                    # escape
                    flag = True
                    temp += "_"
                else:
                    result.append(temp)
                    temp = ""
            else:
                temp += c
        
        if temp != None:
            result.append(temp)

        return result
            
