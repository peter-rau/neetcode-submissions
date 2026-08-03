class WordDictionary:

    def __init__(self):
        self.trie = dict()

    def addWord(self, word: str) -> None:
        curr = self.trie
        for i, c in enumerate(word):
            if c not in curr:
                curr[c] = [dict(), False]
            
            if i == len(word) - 1:
                # last char
                curr[c][1] = True
            
            curr = curr[c][0]
        

    def search(self, word: str) -> bool:
        def dfs(curr, subWord):
            for i, c in enumerate(subWord):
                if c != ".":
                    if c not in curr:
                        return False
                    if i == len(subWord) - 1 and curr[c][1]:
                        return True
                    curr = curr[c][0]
                else:
                    res = []
                    for k, v in curr.items():
                        res.append(dfs(curr, k+subWord[i+1:]))
                    return any(res)
                    curr = curr[c][0]
            return False
        
        return dfs(self.trie, word)
            




            